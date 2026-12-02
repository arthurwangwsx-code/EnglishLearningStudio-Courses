"""Build reviewed content and obtain a local Ed25519 seal. Never publishes.

The native tool reads a private key only from its explicitly selected private
directory. Python receives public metadata, never the private key bytes.
"""
import argparse
import base64
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import build_package
from validate import require, unique_json

PUBLIC_FIELDS = {'formatVersion', 'algorithm', 'repositoryID', 'channel', 'keyID',
                 'publicKeyBase64', 'publicKeySHA256', 'storage', 'independentRecoveryVerified', 'state'}
ENVELOPE_FIELDS = {'formatVersion', 'algorithm', 'repositoryID', 'channel', 'keyID',
                   'manifestBase64', 'signatureBase64'}


class SigningError(ValueError):
    pass


def strict_json(data):
    def bad_constant(_):
        raise SigningError('Nonfinite JSON is not a signing artifact')
    return json.loads(data.decode('utf-8'), object_pairs_hook=unique_json, parse_constant=bad_constant)


def canonical_base64(value, count=None):
    require(isinstance(value, str), 'Base64 string required')
    data = base64.b64decode(value, validate=True)
    require(base64.b64encode(data).decode('ascii') == value and (count is None or len(data) == count), 'invalid Base64 bytes')
    return data


def run_signer(signer, command, directory, key_id, channel, extra=()):
    result = subprocess.run([str(signer), command, '--key-directory', str(directory),
                             '--key-id', key_id, '--channel', channel, *map(str, extra)],
                            stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=False)
    if result.returncode:
        # A caller-selected process can return arbitrary stderr. Never echo it
        # into publication logs, and never infer absence of an output file.
        raise SigningError('Local signing was not confirmed; preserve unsigned/public artifacts. No release was created.')
    require(len(result.stdout) <= 8192, 'signer metadata exceeded limit')
    try:
        info = strict_json(result.stdout)
    except (ValueError, UnicodeError):
        raise SigningError('Signer metadata is invalid; no private data is included here') from None
    fields = PUBLIC_FIELDS | ({'manifestSHA256', 'envelopeSHA256'} if command in {'sign', 'verify'} else set())
    require(isinstance(info, dict) and set(info) == fields, 'signer must return only the specified public fields')
    require(type(info['formatVersion']) is int and info['formatVersion'] == 1
            and info['algorithm'] == 'Ed25519' and type(info['repositoryID']) is int
            and info['repositoryID'] == build_package.REPOSITORY_ID
            and info['channel'] == channel and info['keyID'] == key_id
            and info['storage'] == 'project-git-ignored-private-file'
            and info['independentRecoveryVerified'] is False
            and info['state'] == {'sign':'signed-not-published','verify':'verified-not-published','public':'key-available-not-published'}.get(command),
            'signer identity or state mismatch')
    public = canonical_base64(info['publicKeyBase64'], 32)
    require(hashlib.sha256(public).hexdigest() == info['publicKeySHA256'], 'signer public fingerprint mismatch')
    return info


def build_and_sign(source, output, version, sequence, signer, key_directory, key_id, channel,
                   expected_public_key_sha256, media_licenses=None, *, allow_drafts=False):
    require(channel in {'pilot', 'stable'} and isinstance(key_id, str)
            and re.fullmatch(r'[a-z][a-z0-9-]{0,95}', key_id, re.ASCII), 'invalid signing scope')
    require(isinstance(expected_public_key_sha256, str)
            and re.fullmatch(r'[0-9a-f]{64}', expected_public_key_sha256), 'explicit approved public fingerprint required')
    signer = Path(signer).absolute()
    require(signer.is_file() and not signer.is_symlink() and signer == signer.resolve(), 'canonical native signer required')
    # Existing package gates perform source, editorial declaration and rights
    # checks. Ineligible drafts never reach any key operation.
    declaration = build_package.build(source, output, version, sequence, media_licenses,
                                      channel=channel, allow_drafts=allow_drafts)
    output = Path(output).absolute()
    manifest = build_package.read_regular(output, 'manifest.json', 2 * 1048576)
    before = run_signer(signer, 'public', key_directory, key_id, channel)
    require(before['publicKeySHA256'] == expected_public_key_sha256, 'approved public fingerprint differs; do not replace a key')
    signed = run_signer(signer, 'sign', key_directory, key_id, channel,
                        ['--manifest', output/'manifest.json', '--output', output/'envelope.json'])
    require(signed['publicKeySHA256'] == expected_public_key_sha256
            and signed['publicKeyBase64'] == before['publicKeyBase64'], 'key changed while signing')
    seal = build_package.read_regular(output, 'envelope.json', 3 * 1048576)
    obj = strict_json(seal)
    require(isinstance(obj, dict) and set(obj) == ENVELOPE_FIELDS, 'invalid envelope fields')
    require(type(obj['formatVersion']) is int and obj['formatVersion'] == 1 and obj['algorithm'] == 'Ed25519'
            and type(obj['repositoryID']) is int and obj['repositoryID'] == build_package.REPOSITORY_ID
            and obj['channel'] == channel and obj['keyID'] == key_id, 'envelope signing context mismatch')
    require(canonical_base64(obj['manifestBase64']) == manifest, 'original manifest bytes were not preserved')
    canonical_base64(obj['signatureBase64'], 64)
    require(signed['manifestSHA256'] == build_package.digest(manifest)
            and signed['envelopeSHA256'] == build_package.digest(seal), 'signed artifact digest mismatch')
    require(build_package.read_regular(output, 'manifest.json', 2 * 1048576) == manifest
            and build_package.digest(build_package.read_regular(output, 'courses.zip', 100 * 1048576)) == declaration['packageSHA256'],
            'unsigned artifact changed while signing')
    receipt = dict(state='signed-not-published', repositoryID=build_package.REPOSITORY_ID, channel=channel,
                   keyID=key_id, publicKeyBase64=before['publicKeyBase64'], publicKeySHA256=expected_public_key_sha256,
                   manifestSHA256=build_package.digest(manifest), envelopeSHA256=build_package.digest(seal),
                   packageSHA256=declaration['packageSHA256'], editorialReviewPerformedByTool=False,
                   clientInstallationVerified=False, published=False)
    descriptor = os.open(output/'signed-artifacts.json', os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW, 0o600)
    with os.fdopen(descriptor, 'w') as handle:
        json.dump(receipt, handle, sort_keys=True, separators=(',', ':')); handle.write('\n'); handle.flush(); os.fsync(handle.fileno())
    return receipt


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ['source', 'output', 'signer', 'key-directory']:
        parser.add_argument('--'+name, required=True, type=Path)
    for name in ['content-version', 'key-id', 'channel', 'expected-public-key-sha256']:
        parser.add_argument('--'+name, required=True)
    parser.add_argument('--sequence', required=True, type=int)
    parser.add_argument('--media-licenses', type=Path)
    parser.add_argument('--allow-drafts', action='store_true')
    args = parser.parse_args()
    try:
        licenses = strict_json(args.media_licenses.read_bytes()) if args.media_licenses else None
        result = build_and_sign(args.source, args.output, args.content_version, args.sequence,
                                args.signer, args.key_directory, args.key_id, args.channel,
                                args.expected_public_key_sha256, licenses, allow_drafts=args.allow_drafts)
        print(json.dumps(result, sort_keys=True))
    except (ValueError, OSError):
        raise SystemExit('Package/signing not confirmed. Preserve existing artifacts; nothing was published.') from None


if __name__ == '__main__':
    main()
