"""Bind immutable prepared artifacts to an append-only issuance intent and seal.

No network publication. Python receives only public signer metadata. Retrying
an issued package verifies its original envelope instead of signing it again.
"""
import argparse
import fcntl
import json
import os
from pathlib import Path
import re
import stat
import build_package as package
import sign_package as signing
from validate import require

VERSION = r'[0-9]{1,4}\.[0-9]{1,4}\.[0-9]{1,4}'
HASH = r'[a-f0-9]{64}'
COMMON = {'formatVersion', 'repositoryID', 'channel', 'sequence', 'contentVersion', 'keyID', 'publicKeySHA256', 'kind'}
ISSUANCE = COMMON | {'manifestSHA256', 'packageSHA256', 'packageBytes', 'sourceCommit'}
RESERVATION = COMMON | {'purpose'}
SEAL = {'formatVersion', 'intentSHA256', 'manifestSHA256', 'envelopeSHA256', 'packageSHA256'}


def encoded(row):
    return json.dumps(row, sort_keys=True, separators=(',', ':')).encode() + b'\n'


def append_file(root, name, data):
    fd = os.open(root/name, os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW, 0o600)
    with os.fdopen(fd, 'wb') as out:
        out.write(data); out.flush(); os.fsync(out.fileno())
    fd = os.open(root, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW)
    try: os.fsync(fd)
    finally: os.close(fd)


def read_json(root, name):
    return signing.strict_json(package.read_regular(root, name, 64 * 1024))


def validate_intent(row):
    require(isinstance(row, dict) and row.get('kind') in {'issuance', 'reservation'}, 'invalid ledger entry')
    require(set(row) == (ISSUANCE if row['kind'] == 'issuance' else RESERVATION), 'invalid ledger fields')
    require(type(row['formatVersion']) is int and row['formatVersion'] == 1
            and type(row['repositoryID']) is int and row['repositoryID'] == package.REPOSITORY_ID
            and row['channel'] in {'pilot', 'stable'} and type(row['sequence']) is int
            and 0 < row['sequence'] <= 2**63-1 and isinstance(row['contentVersion'], str)
            and re.fullmatch(VERSION, row['contentVersion']) and isinstance(row['keyID'], str)
            and re.fullmatch(r'[a-z][a-z0-9-]{0,95}', row['keyID'])
            and isinstance(row['publicKeySHA256'], str) and re.fullmatch(HASH, row['publicKeySHA256']), 'invalid ledger identity')
    if row['kind'] == 'issuance':
        require(all(isinstance(row[k], str) and re.fullmatch(HASH, row[k]) for k in ['manifestSHA256', 'packageSHA256'])
                and type(row['packageBytes']) is int and 0 < row['packageBytes'] <= 100 * 1048576
                and isinstance(row['sourceCommit'], str) and re.fullmatch(r'[a-f0-9]{40}', row['sourceCommit']), 'invalid artifact binding')
    else:
        require(row['purpose'] == 'offline-qualification-not-published', 'invalid reservation')


def validate_seal(row):
    require(isinstance(row, dict) and set(row) == SEAL and type(row['formatVersion']) is int and row['formatVersion'] == 1
            and all(isinstance(row[k], str) and re.fullmatch(HASH, row[k]) for k in SEAL-{'formatVersion'}), 'invalid seal receipt')


def inspect_ledger(root):
    root = Path(root).absolute()
    require(root.is_dir() and root == root.resolve(), 'canonical existing ledger required')
    entries = []
    for path in sorted(root.glob('*.intent.json')):
        old = read_json(root, path.name); validate_intent(old)
        require(path.name == f"{old['channel']}-{old['sequence']:020d}.intent.json", 'ledger filename differs from identity')
        entries.append(old)
    by_name = {f"{e['channel']}-{e['sequence']:020d}.intent.json": e for e in entries}
    versions = {}
    for entry in entries:
        prior = versions.setdefault(entry['contentVersion'], [])
        for old in prior:
            require(old['kind'] == entry['kind'] == 'issuance' and old['channel'] != entry['channel']
                    and old['packageSHA256'] == entry['packageSHA256'] and old['packageBytes'] == entry['packageBytes'], 'conflicting ledger release version')
        prior.append(entry)
    for path in sorted(root.glob('*.seal.json')):
        intent_name = path.name.replace('.seal.json', '.intent.json')
        require(intent_name in by_name and by_name[intent_name]['kind'] == 'issuance', 'orphan seal receipt')
        sealed = read_json(root, path.name); validate_seal(sealed); old = by_name[intent_name]
        require(sealed['intentSHA256'] == package.digest(package.read_regular(root, intent_name, 65536))
                and sealed['manifestSHA256'] == old['manifestSHA256'] and sealed['packageSHA256'] == old['packageSHA256'], 'ledger seal binding differs')
    return entries


class Ledger:
    def __init__(self, root):
        self.root = Path(root).absolute()
        require(self.root.is_dir() and self.root == self.root.resolve() and not self.root.is_symlink(), 'canonical existing ledger required')
        self.fd = None

    def __enter__(self):
        self.fd = os.open(self.root/'.issuer.lock', os.O_RDWR | os.O_CREAT | os.O_NOFOLLOW | os.O_NONBLOCK, 0o600)
        try:
            info = os.fstat(self.fd)
            require(stat.S_ISREG(info.st_mode) and info.st_nlink == 1 and info.st_uid == os.getuid(), 'unsafe issuer lock')
            try: fcntl.flock(self.fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
            except BlockingIOError: raise ValueError('issuer is active; preserve its lease') from None
        except BaseException:
            os.close(self.fd); self.fd = None
            raise
        return self

    def __exit__(self, *_):
        if self.fd is not None: os.close(self.fd)

    def name(self, row):
        return f"{row['channel']}-{row['sequence']:020d}.intent.json"

    def reserve(self, row):
        validate_intent(row); name = self.name(row)
        entries = inspect_ledger(self.root)
        existing = next((e for e in entries if self.name(e) == name), None)
        if existing is not None:
            require(existing == row, 'version/sequence intent already bound to different artifacts')
            return name
        require(row['sequence'] > max((e['sequence'] for e in entries if e['channel'] == row['channel']), default=0), 'remote sequence must increase')
        for old in entries:
            if old['contentVersion'] == row['contentVersion']:
                require(old['kind'] == row['kind'] == 'issuance' and old['packageSHA256'] == row['packageSHA256']
                        and old['packageBytes'] == row['packageBytes'] and old['channel'] != row['channel'], 'content version already issued or reserved')
        append_file(self.root, name, encoded(row)); return name

    def seal(self, name, row):
        validate_seal(row)
        path = name.replace('.intent.json', '.seal.json')
        if (self.root/path).exists() or (self.root/path).is_symlink():
            require(read_json(self.root, path) == row, 'original seal receipt differs; do not re-sign')
        else: append_file(self.root, path, encoded(row))


def issue(prepared, ledger, signer, key_directory, key_id, channel, fingerprint, source_commit):
    prepared, signer = Path(prepared).absolute(), Path(signer).absolute()
    require(prepared.is_dir() and prepared == prepared.resolve() and signer.is_file()
            and signer == signer.resolve(), 'canonical prepared artifacts and native signer required')
    manifest = package.read_regular(prepared, 'manifest.json', 2*1048576)
    declaration = signing.strict_json(manifest)
    payload = package.read_regular(prepared, 'courses.zip', 100*1048576)
    require(isinstance(declaration, dict) and declaration.get('repositoryID') == package.REPOSITORY_ID
            and declaration.get('packageBytes') == len(payload) and declaration.get('packageSHA256') == package.digest(payload), 'prepared payload differs from declaration')
    require(channel != 'stable' or 'course.pilot-draft.v1' not in declaration.get('requiredCapabilities', []), 'draft preview is pilot-only')
    row = dict(formatVersion=1, repositoryID=package.REPOSITORY_ID, channel=channel,
               sequence=declaration.get('sequence'), contentVersion=declaration.get('contentVersion'),
               keyID=key_id, publicKeySHA256=fingerprint, kind='issuance', manifestSHA256=package.digest(manifest),
               packageSHA256=package.digest(payload), packageBytes=len(payload), sourceCommit=source_commit)
    validate_intent(row)
    public = signing.run_signer(signer, 'public', key_directory, key_id, channel)
    require(public['publicKeySHA256'] == fingerprint, 'approved public identity differs')
    with Ledger(ledger) as journal:
        name = journal.reserve(row)
        seal_name = name.replace('.intent.json', '.seal.json')
        envelope = prepared/'envelope.json'
        if not envelope.exists() and not envelope.is_symlink():
            require(not (journal.root/seal_name).exists() and not (journal.root/seal_name).is_symlink(), 'issued original seal is missing; recover it instead of re-signing')
            signing.run_signer(signer, 'sign', key_directory, key_id, channel,
                               ['--manifest', prepared/'manifest.json', '--output', envelope])
        raw_seal = package.read_regular(prepared, 'envelope.json', 3*1048576)
        seal = signing.strict_json(raw_seal)
        require(isinstance(seal, dict) and set(seal) == signing.ENVELOPE_FIELDS
                and signing.canonical_base64(seal.get('manifestBase64')) == manifest, 'original manifest bytes differ')
        verified = signing.run_signer(signer, 'verify', key_directory, key_id, channel,
                                     ['--manifest', prepared/'manifest.json', '--envelope', envelope])
        require(verified['publicKeySHA256'] == fingerprint and verified['manifestSHA256'] == package.digest(manifest)
                and verified['envelopeSHA256'] == package.digest(raw_seal), 'original seal verification differs')
        require(package.read_regular(prepared, 'manifest.json', 2*1048576) == manifest
                and package.read_regular(prepared, 'courses.zip', 100*1048576) == payload, 'prepared bytes changed while issuing')
        receipt = dict(formatVersion=1, intentSHA256=package.digest(package.read_regular(journal.root, name, 65536)),
                       manifestSHA256=package.digest(manifest), envelopeSHA256=package.digest(raw_seal), packageSHA256=package.digest(payload))
        journal.seal(name, receipt)
    return dict(state='issued-not-published', **receipt, channel=channel, sequence=row['sequence'], contentVersion=row['contentVersion'])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest='command', required=True)
    check = commands.add_parser('validate-ledger'); check.add_argument('--ledger', required=True, type=Path)
    prepare = commands.add_parser('issue')
    for field in ['prepared', 'ledger', 'signer', 'key-directory']:prepare.add_argument('--'+field, required=True, type=Path)
    for field in ['key-id', 'channel', 'expected-public-key-sha256', 'source-commit']:prepare.add_argument('--'+field, required=True)
    args=parser.parse_args()
    try:
        if args.command=='validate-ledger':result=dict(state='ledger-validated-not-published',entries=len(inspect_ledger(args.ledger)))
        else:result=issue(args.prepared,args.ledger,args.signer,args.key_directory,args.key_id,args.channel,args.expected_public_key_sha256,args.source_commit)
    except (ValueError,OSError):raise SystemExit('Issuance not confirmed. Preserve artifacts and intent; nothing was published.') from None
    print(json.dumps(result,sort_keys=True))
if __name__=='__main__':main()
