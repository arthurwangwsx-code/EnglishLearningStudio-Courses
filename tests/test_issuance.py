"""Ledger admission and recovery. Mock seals are not cryptographic evidence."""
import base64
import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
import build_package
import issue_package as issuer
import test_package


class IssuanceTests(unittest.TestCase):
    fingerprint = 'b'*64
    source_commit = 'a'*40

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(); self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name).resolve(); self.ledger = self.root/'issued'; self.ledger.mkdir()
        self.source = test_package.PackageTests().source(self.root)
        self.signer = self.root/'signer'; self.signer.write_text('mock process only')
        self.output = self.prepare('first'); self.calls=[]; self.lost_ack=False; self.change_payload=False
        self.public_fingerprint=self.fingerprint
        self.mock=patch.object(issuer.signing,'run_signer',side_effect=self.fake); self.mock.start(); self.addCleanup(self.mock.stop)

    def prepare(self, name, version='0.2.0', sequence=2):
        out = self.root/name
        build_package.build(self.source,out,version,sequence,channel='pilot')
        return out

    def fake(self, signer, command, directory, key_id, channel, extra=()):
        self.calls.append(command)
        info={'publicKeySHA256':self.public_fingerprint}
        if command=='public': return info
        options=dict(zip(extra[::2],extra[1::2])); manifest=Path(options['--manifest']).read_bytes()
        if command=='sign':
            row=dict(formatVersion=1,algorithm='Ed25519',repositoryID=1479453367,channel=channel,keyID=key_id,
                manifestBase64=base64.b64encode(manifest).decode(),signatureBase64=base64.b64encode(bytes(64)).decode())
            with Path(options['--output']).open('xb') as out:out.write(issuer.encoded(row))
            if self.change_payload:
                path=Path(options['--manifest']).parent/'courses.zip';path.write_bytes(path.read_bytes()+b'changed')
            if self.lost_ack:raise ValueError('lost acknowledgement after file write')
        else:
            seal=Path(options['--envelope']).read_bytes();row=json.loads(seal)
            if base64.b64decode(row['signatureBase64'])!=bytes(64):raise ValueError('fake verify rejected changed signature')
            info.update(manifestSHA256=build_package.digest(manifest),envelopeSHA256=build_package.digest(seal))
        return info

    def issue(self, output=None, channel='pilot', source_commit=None):
        return issuer.issue(output or self.output,self.ledger,self.signer,self.root/'keys','qa-issuer',channel,self.fingerprint,source_commit or self.source_commit)

    def intents(self):return list(self.ledger.glob('*.intent.json'))
    def seals(self):return list(self.ledger.glob('*.seal.json'))

    def test_issues_exact_intent_and_seal_without_publication(self):
        result=self.issue();self.assertEqual(result['state'],'issued-not-published')
        self.assertEqual(self.calls,['public','sign','verify']);self.assertEqual(len(self.intents()),1);self.assertEqual(len(self.seals()),1)
        intent=json.loads(self.intents()[0].read_bytes());seal=json.loads(self.seals()[0].read_bytes())
        self.assertEqual(intent['sourceCommit'],self.source_commit);self.assertEqual(seal['intentSHA256'],build_package.digest(self.intents()[0].read_bytes()))

    def test_identical_retry_verifies_original_without_a_second_signature(self):
        first=self.issue();raw=(self.output/'envelope.json').read_bytes();second=self.issue()
        self.assertEqual(first,second);self.assertEqual(self.calls.count('sign'),1);self.assertEqual(self.calls.count('verify'),2)
        self.assertEqual((self.output/'envelope.json').read_bytes(),raw)

    def test_lost_signer_acknowledgement_resumes_from_existing_original(self):
        self.lost_ack=True
        with self.assertRaises(ValueError):self.issue()
        self.assertEqual(len(self.intents()),1);self.assertEqual(self.seals(),[])
        raw=(self.output/'envelope.json').read_bytes();self.lost_ack=False;self.issue()
        self.assertEqual(self.calls.count('sign'),1);self.assertEqual((self.output/'envelope.json').read_bytes(),raw)

    def test_missing_sealed_original_is_not_resigned(self):
        self.issue();(self.output/'envelope.json').unlink()
        with self.assertRaisesRegex(ValueError,'original seal is missing'):self.issue()
        self.assertEqual(self.calls.count('sign'),1)

    def test_same_sequence_cannot_bind_another_manifest(self):
        self.issue();other=self.prepare('second','0.2.1',2)
        with self.assertRaisesRegex(ValueError,'already bound'):self.issue(other)
        self.assertEqual(self.calls.count('sign'),1);self.assertFalse((other/'envelope.json').exists())

    def test_older_sequence_cannot_follow_a_newer_issuance(self):
        self.issue();other=self.prepare('second','0.1.9',1)
        with self.assertRaisesRegex(ValueError,'must increase'):self.issue(other)
        self.assertEqual(self.calls.count('sign'),1)

    def test_same_channel_version_cannot_gain_another_sequence(self):
        self.issue();other=self.prepare('second','0.2.0',3)
        with self.assertRaisesRegex(ValueError,'version already'):self.issue(other)
        self.assertEqual(self.calls.count('sign'),1)

    def test_identical_payload_can_be_promoted_to_an_independent_channel(self):
        self.issue();other=self.prepare('second','0.2.0',1)
        result=self.issue(other,channel='stable');self.assertEqual(result['sequence'],1);self.assertEqual(len(self.intents()),2)

    def test_other_channel_cannot_reuse_version_with_a_different_payload(self):
        self.issue()
        p=self.source/'lessons/email-messaging-008.md';p.write_text(p.read_text()+'\nAdditional authored note.\n')
        other=self.prepare('second','0.2.0',1)
        with self.assertRaisesRegex(ValueError,'version already'):self.issue(other,channel='stable')
        self.assertEqual(self.calls.count('sign'),1)

    def test_wrong_public_fingerprint_stops_before_reserving_or_signing(self):
        self.public_fingerprint='c'*64
        with self.assertRaisesRegex(ValueError,'identity differs'):self.issue()
        self.assertEqual(self.intents(),[]);self.assertNotIn('sign',self.calls)

    def test_changed_payload_stops_before_any_key_operation(self):
        p=self.output/'courses.zip';p.write_bytes(p.read_bytes()+b'x')
        with self.assertRaisesRegex(ValueError,'payload differs'):self.issue()
        self.assertEqual(self.calls,[]);self.assertEqual(self.intents(),[])

    def test_existing_symlink_seal_is_never_replaced_or_followed(self):
        target=self.root/'unrelated';target.write_bytes(b'preserve');(self.output/'envelope.json').symlink_to(target)
        with self.assertRaises(OSError):self.issue()
        self.assertEqual(target.read_bytes(),b'preserve');self.assertNotIn('sign',self.calls)

    def test_issuer_lock_refuses_another_writer(self):
        with issuer.Ledger(self.ledger):
            with self.assertRaisesRegex(ValueError,'issuer is active'):self.issue()
        self.assertEqual(self.intents(),[])

    def test_mutation_during_signing_retains_intent_and_refuses_a_seal_receipt(self):
        self.change_payload=True
        with self.assertRaisesRegex(ValueError,'changed while issuing'):self.issue()
        self.assertEqual(len(self.intents()),1);self.assertEqual(self.seals(),[])

    def test_offline_reservation_and_invalid_source_identity_are_not_online_issuances(self):
        row=dict(formatVersion=1,repositoryID=1479453367,channel='pilot',sequence=2,contentVersion='0.2.0',keyID='qa-issuer',publicKeySHA256=self.fingerprint,kind='reservation',purpose='offline-qualification-not-published')
        with issuer.Ledger(self.ledger) as ledger:ledger.reserve(row)
        with self.assertRaisesRegex(ValueError,'already bound'):self.issue()
        with self.assertRaisesRegex(ValueError,'artifact binding'):self.issue(source_commit='not-a-commit')
        self.assertNotIn('sign',self.calls)

    def test_corrupt_seal_receipt_is_not_an_identical_success(self):
        self.issue();path=self.seals()[0];row=json.loads(path.read_bytes());row['formatVersion']=True;path.write_bytes(issuer.encoded(row))
        with self.assertRaisesRegex(ValueError,'invalid seal'):self.issue()
        self.assertEqual(self.calls.count('sign'),1)

    def test_orphan_seal_stops_before_any_signature(self):
        (self.ledger/'pilot-00000000000000000005.seal.json').write_text('{}')
        with self.assertRaisesRegex(ValueError,'orphan'):self.issue()
        self.assertNotIn('sign',self.calls)

    def test_repository_ledger_is_readonly_validated_and_matches_known_public_identity(self):
        root=Path(__file__).resolve().parents[1];entries=issuer.inspect_ledger(root/'publisher/issued')
        self.assertGreaterEqual(len(entries),1)
        for row in entries:
            public=json.loads((root/'publisher/public-keys'/f"{row['keyID']}.json").read_bytes())
            self.assertEqual(row['publicKeySHA256'],public['publicKeySHA256'])
