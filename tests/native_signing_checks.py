"""Explicit macOS signer qualification; never creates a production identity.

Run after compiling course_signing.swift. cryptography supplies an independent
Ed25519 implementation for this manual qualification, not the ordinary validator.
All private test keys live in newly owned directories and are removed afterwards.
"""
import argparse
import base64
import hashlib
import json
import os
from pathlib import Path
import stat
import subprocess
import tempfile
import unittest
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PublicKey
from cryptography.exceptions import InvalidSignature

SIGNER = None
PRIVATE_PARENT = None


class NativeSigningChecks(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory(prefix='qa-native-', dir=PRIVATE_PARENT)
        self.root = Path(self.temporary.name).resolve(); self.keys = self.root/'keys'
        self.key_id = 'qa-native'
        self.created = self.call('create')
        self.assertEqual(self.created.returncode, 0)
        self.info = json.loads(self.created.stdout)
        self.key_file = self.keys/('1479453367-pilot-'+self.key_id+'.private.json')
        # Never use assertEqual with private bytes: failed assertions must not
        # interpolate a private value into test logs.
        self.private_before = self.key_file.read_bytes()
        self.secret = json.loads(self.private_before)['privateBytes'].encode()
        self.manifest = self.root/'manifest.json'
        self.raw_manifest = json.dumps(dict(formatVersion=2, repositoryID=1479453367, contentVersion='0.0.1',
            sequence=1, schemaVersion=1, minRendererVersion=2, packageSHA256='a'*64, packageBytes=1,
            maximumUnpackedBytes=1, lessons=[dict(id='qa-course', revision=1, path='lessons/qa-course.md',
            sha256='b'*64, bytes=1)], assets=[], requiredCapabilities=['course.text.v1']),
            separators=(',', ':')).encode()+b'\n'
        self.manifest.write_bytes(self.raw_manifest)
        self.output = self.root/'envelope.json'

    def tearDown(self):
        self.temporary.cleanup()

    def call(self, command, channel='pilot', key_id='qa-native', directory=None, extra=()):
        result = subprocess.run([str(SIGNER), command, '--key-directory', str(directory or self.keys),
            '--key-id', key_id, '--channel', channel, *map(str, extra)], stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        if hasattr(self, 'secret'):
            self.assertTrue(self.secret not in result.stdout+result.stderr, 'private key material must not be emitted')
        return result

    def sign(self, manifest=None, output=None):
        return self.call('sign', extra=['--manifest', manifest or self.manifest, '--output', output or self.output])

    def test_fresh_process_reads_same_public_key_without_rewriting_private_file(self):
        public = self.call('public'); repeated = self.call('create')
        self.assertEqual(public.returncode, 0); self.assertEqual(repeated.returncode, 0)
        self.assertEqual(json.loads(public.stdout)['publicKeyBase64'], self.info['publicKeyBase64'])
        self.assertEqual(json.loads(repeated.stdout)['publicKeySHA256'], self.info['publicKeySHA256'])
        self.assertTrue(self.key_file.read_bytes() == self.private_before, 'create must not replace an existing identity')
        self.assertEqual(stat.S_IMODE(self.keys.stat().st_mode), 0o700)
        self.assertEqual(stat.S_IMODE(self.key_file.stat().st_mode), 0o600)

    def test_exact_bytes_signature_is_verified_by_independent_implementation(self):
        result = self.sign(); self.assertEqual(result.returncode, 0)
        o = json.loads(self.output.read_bytes()); signature = base64.b64decode(o['signatureBase64'])
        self.assertEqual(base64.b64decode(o['manifestBase64']), self.raw_manifest)
        prefix = ('ELS-COURSE-MANIFEST-SIGNATURE-V1\nrepositoryID:1479453367\nchannel:pilot\nkeyID:qa-native\nmanifestBytes:'
                  +str(len(self.raw_manifest))+'\n').encode()
        public = Ed25519PublicKey.from_public_bytes(base64.b64decode(self.info['publicKeyBase64']))
        public.verify(signature, prefix+self.raw_manifest)
        with self.assertRaises(InvalidSignature): public.verify(signature, prefix+self.raw_manifest+b'\n')
        with self.assertRaises(InvalidSignature): public.verify(signature, prefix.replace(b'channel:pilot', b'channel:stable')+self.raw_manifest)

    def test_private_file_copy_restores_the_same_key_in_a_fresh_process(self):
        restored = self.root/'restored'; restored.mkdir(mode=0o700)
        descriptor = os.open(restored/self.key_file.name, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
        with os.fdopen(descriptor, 'wb') as handle:
            handle.write(self.private_before); handle.flush(); os.fsync(handle.fileno())
        public = self.call('public', directory=restored)
        self.assertEqual(public.returncode, 0)
        self.assertEqual(json.loads(public.stdout)['publicKeySHA256'], self.info['publicKeySHA256'])
        result = self.call('sign', directory=restored, extra=['--manifest', self.manifest, '--output', self.output])
        self.assertEqual(result.returncode, 0)
        seal = json.loads(self.output.read_bytes())
        prefix = ('ELS-COURSE-MANIFEST-SIGNATURE-V1\nrepositoryID:1479453367\nchannel:pilot\nkeyID:qa-native\nmanifestBytes:'+str(len(self.raw_manifest))+'\n').encode()
        Ed25519PublicKey.from_public_bytes(base64.b64decode(self.info['publicKeyBase64'])).verify(
            base64.b64decode(seal['signatureBase64']), prefix+self.raw_manifest)

    def test_wrong_channel_and_missing_identity_are_not_created_by_read(self):
        self.assertNotEqual(self.call('public', channel='stable').returncode, 0)
        self.assertNotEqual(self.call('public', key_id='not-present').returncode, 0)
        self.assertEqual(len(list(self.keys.iterdir())), 1)

    def test_preview_capability_can_only_be_signed_for_pilot_with_renderer2(self):
        row = json.loads(self.raw_manifest); row['requiredCapabilities'].append('course.pilot-draft.v1')
        self.manifest.write_text(json.dumps(row))
        self.assertEqual(self.sign().returncode, 0)
        self.output.unlink()
        stable = self.call('create', channel='stable'); self.assertEqual(stable.returncode, 0)
        result = self.call('sign', channel='stable', extra=['--manifest', self.manifest, '--output', self.output])
        self.assertNotEqual(result.returncode, 0); self.assertFalse(self.output.exists())
        row['minRendererVersion'] = 1; self.manifest.write_text(json.dumps(row))
        self.assertNotEqual(self.sign().returncode, 0); self.assertFalse(self.output.exists())

    def test_published_renderer3_signs_an_explicit_stable_identity(self):
        created = self.call('create', channel='stable')
        self.assertEqual(created.returncode, 0)
        row = json.loads(self.raw_manifest)
        row['minRendererVersion'] = 3
        row['requiredCapabilities'].append('course.published.v1')
        raw = json.dumps(row, separators=(',', ':')).encode() + b'\n'
        self.manifest.write_bytes(raw)
        signed = self.call('sign', channel='stable',
            extra=['--manifest', self.manifest, '--output', self.output])
        self.assertEqual(signed.returncode, 0)
        seal = json.loads(self.output.read_bytes())
        self.assertEqual(seal['channel'], 'stable')
        self.assertEqual(base64.b64decode(seal['manifestBase64']), raw)
        prefix = ('ELS-COURSE-MANIFEST-SIGNATURE-V1\nrepositoryID:1479453367\n'
            'channel:stable\nkeyID:qa-native\nmanifestBytes:'+str(len(raw))+'\n').encode()
        public = Ed25519PublicKey.from_public_bytes(base64.b64decode(json.loads(created.stdout)['publicKeyBase64']))
        public.verify(base64.b64decode(seal['signatureBase64']), prefix+raw)
        self.assertEqual(self.call('verify', channel='stable',
            extra=['--manifest', self.manifest, '--envelope', self.output]).returncode, 0)
        self.assertTrue(self.key_file.read_bytes() == self.private_before, 'original pilot key must be preserved')

    def test_published_capability_rejects_older_and_unknown_renderers(self):
        self.assertEqual(self.call('create', channel='stable').returncode, 0)
        for version in [1, 2, 4]:
            row = json.loads(self.raw_manifest)
            row['minRendererVersion'] = version
            row['requiredCapabilities'].append('course.published.v1')
            self.manifest.write_text(json.dumps(row))
            self.assertNotEqual(self.call('sign', channel='stable',
                extra=['--manifest', self.manifest, '--output', self.output]).returncode, 0)
            self.assertFalse(self.output.exists())

    def test_verify_reuses_original_seal_without_rewriting_it(self):
        self.assertEqual(self.sign().returncode, 0)
        before = self.output.read_bytes(); key_before = self.key_file.read_bytes()
        result = self.call('verify', extra=['--manifest', self.manifest, '--envelope', self.output])
        self.assertEqual(result.returncode, 0); info = json.loads(result.stdout)
        self.assertEqual(info['state'], 'verified-not-published')
        self.assertEqual(info['envelopeSHA256'], hashlib.sha256(before).hexdigest())
        self.assertEqual(self.output.read_bytes(), before); self.assertEqual(self.key_file.read_bytes(), key_before)

    def test_verify_rejects_changed_signature_and_changed_original_bytes(self):
        self.assertEqual(self.sign().returncode, 0); original = self.output.read_bytes()
        row = json.loads(original); row['signatureBase64'] = base64.b64encode(bytes(64)).decode()
        self.output.write_text(json.dumps(row))
        self.assertNotEqual(self.call('verify', extra=['--manifest', self.manifest, '--envelope', self.output]).returncode, 0)
        self.output.write_bytes(original); self.manifest.write_bytes(self.raw_manifest+b'\n')
        self.assertNotEqual(self.call('verify', extra=['--manifest', self.manifest, '--envelope', self.output]).returncode, 0)

    def test_verify_refuses_private_input_and_a_symlink_envelope(self):
        self.assertNotEqual(self.call('verify', extra=['--manifest', self.manifest, '--envelope', self.key_file]).returncode, 0)
        self.assertEqual(self.sign().returncode, 0); link = self.root/'seal-link'; link.symlink_to(self.output)
        self.assertNotEqual(self.call('verify', extra=['--manifest', self.manifest, '--envelope', link]).returncode, 0)

    def test_private_file_input_is_not_encoded_into_a_public_envelope(self):
        result = self.sign(manifest=self.key_file)
        self.assertNotEqual(result.returncode, 0); self.assertFalse(self.output.exists())

    def test_bad_private_permissions_are_refused_without_changing_the_key(self):
        self.key_file.chmod(0o644)
        self.assertNotEqual(self.call('public').returncode, 0)
        self.key_file.chmod(0o600)
        self.assertEqual(self.call('public').returncode, 0)
        self.assertTrue(self.key_file.read_bytes() == self.private_before)

    def test_bad_directory_permissions_are_refused(self):
        self.keys.chmod(0o755)
        self.assertNotEqual(self.call('public').returncode, 0)
        self.keys.chmod(0o700)

    def test_hardlinked_private_key_is_refused(self):
        link = self.root/'hardlink'; os.link(self.key_file, link)
        self.assertNotEqual(self.call('public').returncode, 0)
        link.unlink(); self.assertEqual(self.call('public').returncode, 0)

    def test_private_key_symlink_is_refused_and_target_preserved(self):
        saved = self.keys/'saved-original'; self.key_file.rename(saved); self.key_file.symlink_to(saved)
        self.assertNotEqual(self.call('public').returncode, 0)
        self.assertTrue(saved.read_bytes() == self.private_before)
        self.key_file.unlink(); saved.rename(self.key_file)

    def test_private_directory_symlink_is_refused(self):
        link = self.root/'directory-link'; link.symlink_to(self.keys, target_is_directory=True)
        self.assertNotEqual(self.call('public', directory=link).returncode, 0)
        self.assertNotEqual(self.call('create', directory=link).returncode, 0)
        self.assertTrue(self.key_file.read_bytes() == self.private_before)

    def test_pending_private_write_blocks_replacement(self):
        target = self.keys/'1479453367-pilot-not-present.private.json'
        pending = self.keys/('.'+target.name+'.pending-qualification')
        pending.write_bytes(b'uncertain-owned-test-material'); pending.chmod(0o600)
        result = self.call('create', key_id='not-present')
        self.assertNotEqual(result.returncode, 0); self.assertFalse(target.exists())
        self.assertEqual(pending.read_bytes(), b'uncertain-owned-test-material')

    def test_corrupt_key_is_not_replaced_or_repaired_implicitly(self):
        self.key_file.write_bytes(b'not a key')
        self.assertNotEqual(self.call('create').returncode, 0)
        self.assertEqual(self.key_file.read_bytes(), b'not a key')

    def test_stored_scope_cannot_be_rebound(self):
        value = json.loads(self.private_before); value['channel'] = 'stable'
        self.key_file.write_text(json.dumps(value))
        self.assertNotEqual(self.call('public').returncode, 0)

    def test_existing_output_is_immutable(self):
        self.output.write_bytes(b'preserve prior output')
        self.assertNotEqual(self.sign().returncode, 0)
        self.assertEqual(self.output.read_bytes(), b'preserve prior output')

    def test_input_symlink_empty_and_over_limit_are_refused(self):
        link = self.root/'link.json'; link.symlink_to(self.manifest)
        for path in [link, self.root/'empty.json', self.root/'large.json']:
            if path.name == 'empty.json': path.write_bytes(b'')
            if path.name == 'large.json': path.write_bytes(b' '*(2*1048576+1))
            self.assertNotEqual(self.sign(manifest=path).returncode, 0)
            self.assertFalse(self.output.exists())

    def test_invalid_key_ids_and_duplicate_arguments_fail_before_creating_keys(self):
        for key in ['qa\n', 'Q-Key', 'x'*97, '../qa']:
            self.assertNotEqual(self.call('create', key_id=key).returncode, 0)
        self.assertNotEqual(self.call('public', extra=['--channel', 'pilot']).returncode, 0)
        self.assertEqual(len(list(self.keys.iterdir())), 1)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--signer', required=True, type=Path)
    parser.add_argument('--private-parent', required=True, type=Path)
    parser.add_argument('--evidence', required=True, type=Path)
    args = parser.parse_args()
    global SIGNER, PRIVATE_PARENT
    SIGNER = args.signer.resolve(); PRIVATE_PARENT = args.private_parent.resolve()
    PRIVATE_PARENT.mkdir(parents=True, mode=0o700, exist_ok=True)
    if stat.S_IMODE(PRIVATE_PARENT.stat().st_mode) != 0o700: raise SystemExit('Private test parent must be0700')
    suite = unittest.defaultTestLoader.loadTestsFromTestCase(NativeSigningChecks)
    total = suite.countTestCases()
    result = unittest.TextTestRunner(verbosity=2).run(suite)
    report = {'total':total, 'run':result.testsRun, 'failed':len(result.failures),
              'errors':len(result.errors), 'skipped':len(result.skipped), 'productionKeysTouched':False}
    assert total == result.testsRun
    args.evidence.write_text(json.dumps(report, indent=2)+'\n')
    raise SystemExit(0 if result.wasSuccessful() else 1)


if __name__ == '__main__': main()
