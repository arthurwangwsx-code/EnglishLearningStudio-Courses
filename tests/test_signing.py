"""Workflow/output admission tests. Mock signatures are NOT crypto evidence.

Real native and cross-implementation signing qualification is recorded separately.
"""
import base64
import hashlib
import json
from pathlib import Path
import sys
import tempfile
import types
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT/'scripts'))
import sign_package as signing
import test_package


class SigningWorkflowTests(unittest.TestCase):
    public = bytes(range(32))
    fingerprint = hashlib.sha256(public).hexdigest()

    def invoke(self, folder, action=None, reviewed=True, fingerprint=None, channel='pilot', key_id='qa-workflow', allow_drafts=False):
        source = test_package.PackageTests().source(folder, reviewed=reviewed)
        signer = Path(folder).resolve()/'fake-signer'; signer.write_bytes(b'not executed: subprocess is mocked')
        signer.chmod(0o700)
        output = source.parent/'output'
        def run(args, **kwargs):
            command = args[1]
            info = dict(formatVersion=1, algorithm='Ed25519', repositoryID=1479453367,
                        channel=channel, keyID=key_id, publicKeyBase64=base64.b64encode(self.public).decode(),
                        publicKeySHA256=self.fingerprint, storage='project-git-ignored-private-file',
                        independentRecoveryVerified=False, state='key-available-not-published')
            if command == 'sign':
                raw = (output/'manifest.json').read_bytes()
                seal = dict(formatVersion=1, algorithm='Ed25519', repositoryID=1479453367,
                            channel=channel, keyID=key_id, manifestBase64=base64.b64encode(raw).decode(),
                            signatureBase64=base64.b64encode(bytes(64)).decode())
                (output/'envelope.json').write_text(json.dumps(seal))
                info.update(state='signed-not-published', manifestSHA256=hashlib.sha256(raw).hexdigest(),
                            envelopeSHA256=hashlib.sha256((output/'envelope.json').read_bytes()).hexdigest())
            if action:
                outcome = action(command, output, info)
                if outcome is not None: return outcome
            return types.SimpleNamespace(returncode=0, stdout=json.dumps(info).encode(), stderr=b'')
        with patch.object(signing.subprocess, 'run', side_effect=run) as calls:
            result = signing.build_and_sign(source, output, '0.2.0', 8, signer, source.parent/'private',
                                            key_id, channel, fingerprint or self.fingerprint, allow_drafts=allow_drafts)
        return result, output, calls

    def test_reviewed_workflow_checks_exact_artifacts_but_never_claims_publication(self):
        with tempfile.TemporaryDirectory() as folder:
            result, output, calls = self.invoke(folder)
            self.assertEqual([x.args[0][1] for x in calls.call_args_list], ['public', 'sign'])
            self.assertEqual(json.loads((output/'signed-artifacts.json').read_text()), result)
            self.assertFalse(result['published']); self.assertFalse(result['editorialReviewPerformedByTool'])
            self.assertFalse(result['clientInstallationVerified'])
            self.assertNotIn('privateBytes', result)

    def test_draft_cannot_reach_any_key_operation(self):
        with tempfile.TemporaryDirectory() as folder:
            with patch.object(signing, 'run_signer') as calls:
                with self.assertRaisesRegex(ValueError, 'editorial review'):
                    self.invoke(folder, reviewed=False)
                calls.assert_not_called()
            self.assertFalse((Path(folder)/'output').exists())

    def test_explicit_pilot_signs_a_draft_without_pretending_it_was_reviewed(self):
        with tempfile.TemporaryDirectory() as folder:
            result, output, calls = self.invoke(folder, reviewed=False, allow_drafts=True)
            manifest = json.loads((output/'manifest.json').read_text())
            self.assertIn('course.pilot-draft.v1', manifest['requiredCapabilities'])
            self.assertEqual(result['channel'], 'pilot'); self.assertFalse(result['editorialReviewPerformedByTool'])

    def test_stable_draft_flag_never_reaches_signer(self):
        with tempfile.TemporaryDirectory() as folder:
            with patch.object(signing, 'run_signer') as calls:
                with self.assertRaisesRegex(ValueError, 'explicit pilot'):
                    self.invoke(folder, reviewed=False, channel='stable', allow_drafts=True)
                calls.assert_not_called()

    def test_wrong_public_fingerprint_leaves_unsigned_artifacts_and_no_seal(self):
        with tempfile.TemporaryDirectory() as folder:
            with self.assertRaisesRegex(ValueError, 'fingerprint'):
                self.invoke(folder, fingerprint='0'*64)
            self.assertTrue((Path(folder)/'output/courses.zip').exists())
            self.assertFalse((Path(folder)/'output/envelope.json').exists())

    def test_failed_signer_does_not_echo_stderr_or_create_a_success_receipt(self):
        def fail(command, output, info):
            return types.SimpleNamespace(returncode=1, stdout=b'', stderr=b'SECRET-SHOULD-NOT-APPEAR')
        with tempfile.TemporaryDirectory() as folder:
            with self.assertRaises(signing.SigningError) as error:
                self.invoke(folder, action=fail)
            self.assertNotIn('SECRET', str(error.exception))
            self.assertFalse((Path(folder)/'output/signed-artifacts.json').exists())

    def test_private_or_unknown_signer_metadata_is_refused(self):
        def extra(command, output, info): info['privateBytes'] = 'DO-NOT-ECHO'
        with tempfile.TemporaryDirectory() as folder:
            with self.assertRaisesRegex(ValueError, 'public fields') as error:
                self.invoke(folder, action=extra)
            self.assertNotIn('DO-NOT-ECHO', str(error.exception))

    def test_changed_key_during_signing_rejects(self):
        def changed(command, output, info):
            if command == 'sign':
                public = bytes(reversed(self.public)); info['publicKeyBase64'] = base64.b64encode(public).decode()
                info['publicKeySHA256'] = hashlib.sha256(public).hexdigest()
        with tempfile.TemporaryDirectory() as folder:
            with self.assertRaisesRegex(ValueError, 'key changed'):
                self.invoke(folder, action=changed)

    def test_manifest_or_payload_modified_after_signing_rejects(self):
        for filename in ['manifest.json', 'courses.zip']:
            with self.subTest(filename=filename), tempfile.TemporaryDirectory() as folder:
                def change(command, output, info):
                    if command == 'sign':
                        p = output/filename; p.write_bytes(p.read_bytes()+b'\n')
                with self.assertRaisesRegex(ValueError, 'artifact changed'):
                    self.invoke(folder, action=change)
                self.assertFalse((Path(folder)/'output/signed-artifacts.json').exists())

    def test_wrong_envelope_context_or_noncanonical_bytes_reject(self):
        for field, value in [('channel', 'stable'), ('manifestBase64', ' Zm9v'), ('signatureBase64', 'AA==')]:
            with self.subTest(field=field), tempfile.TemporaryDirectory() as folder:
                def change(command, output, info):
                    if command == 'sign':
                        p = output/'envelope.json'; o = json.loads(p.read_text()); o[field] = value; p.write_text(json.dumps(o))
                        info['envelopeSHA256'] = hashlib.sha256(p.read_bytes()).hexdigest()
                with self.assertRaises(ValueError): self.invoke(folder, action=change)

    def test_invalid_context_refused_before_an_output_or_key_operation(self):
        for channel, key in [('preview', 'qa-workflow'), ('pilot', 'qa\n'), ('pilot', 'Q-Key')]:
            with self.subTest(channel=channel, key=key), tempfile.TemporaryDirectory() as folder:
                with self.assertRaisesRegex(ValueError, 'scope'): self.invoke(folder, channel=channel, key_id=key)
                self.assertFalse((Path(folder)/'output').exists())

    def test_original_artifact_directory_is_immutable(self):
        with tempfile.TemporaryDirectory() as folder:
            _, output, _ = self.invoke(folder)
            before = {p.name: p.read_bytes() for p in output.iterdir()}
            with self.assertRaisesRegex(ValueError, 'immutable'):
                signing.build_and_sign(output.parent/'source', output, '0.2.0', 8, output.parent/'fake-signer',
                                       output.parent/'private', 'qa-workflow', 'pilot', self.fingerprint)
            self.assertEqual({p.name:p.read_bytes() for p in output.iterdir()}, before)

    def test_duplicate_json_keys_and_nonfinite_json_reject(self):
        for raw in [b'{"keyID":"a","key\\u0049D":"b"}', b'{"value":NaN}']:
            with self.assertRaises(ValueError): signing.strict_json(raw)
