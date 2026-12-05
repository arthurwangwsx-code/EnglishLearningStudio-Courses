# Local course signing tools

These tools build immutable packages from published or reviewed source and add an Ed25519 manifest seal. They do not publish a Release, update a channel, configure App trust, perform teaching review or install anything. The four examples/ remain drafts and are rejected by the stable build gate. Renderer3 adds course.published.v1 without inventing human review; the new stable identity remains distinct from the retained pilot identity. See [current release contract](PUBLISHED_RELEASE.md). Historical pilot preparation is described below.

## Key storage chosen by the project owner

The owner has authorized a private JSON file in the project's Git-ignored `.local/course-signing/` directory, with0700 directories and0600 files. The file contains the raw signing key as Base64 together with its repository, channel and key ID. Reuse that identity for future authorized project signing; do not request the same permission again. Only public metadata and source code enter Git. The App canonical's ignored directory can be supplied at runtime without making this public tool depend on App source.

The native tool walks directories with NOFOLLOW, checks ownership/permissions and regular-file link count, and publishes a new key with an exclusive atomic rename. Existing keys are read without rewriting. An unfinished write stops creation rather than generating a replacement. There is no production-key delete or implicit repair command. A missing/corrupt existing identity must not silently become a new public key.

## Compile and qualify

Use the workstation's shared build-storage gate around the complete compile/test/evidence pipeline. Reuse the stable `build/ModuleCache` and `build/tools` paths. For standalone development on another workstation, apply that workstation's equivalent project gate.

```sh
mkdir -p build/tools build/evidence
xcrun swiftc -O -module-cache-path build/ModuleCache -o build/tools/els-course-sign scripts/course_signing.swift
python3 -B scripts/validate.py
python3 -B -m unittest discover -s tests
python3 -B tests/native_signing_checks.py --signer build/tools/els-course-sign --private-parent .local/course-signing/qualification --evidence build/evidence/native-signing.json
```

The explicit macOS qualification uses the installed `cryptography` Ed25519 verifier as an independent implementation. It creates only disposable QA keys, and checks process restart, same-key reuse, private permissions, hardlinks/symlinks, unfinished/corrupt files, recovery from a copy, original bytes, wrong scope, input limits and output immutability. The ordinary cross-platform tests use mocked signer output to test workflow admission, not cryptographic correctness. App-native consumption is a separate qualification.

## Reuse an existing identity

Set the directory to the owner's existing ignored location and the ID to the existing public identity. The native commands require an explicit directory; `public` and `sign` never create a missing key.

```sh
course_signing_dir='/absolute/path/to/project/.local/course-signing'
course_key_id='existing-pilot-key-id'
git check-ignore -- "$course_signing_dir/1479453367-pilot-$course_key_id.private.json"
build/tools/els-course-sign public --key-directory "$course_signing_dir" --key-id "$course_key_id" --channel pilot
```

Run `git check-ignore` from the repository owning the private directory. For a genuinely new identity only, explicitly use `create` with a new ID instead of `public`. Repeating `create` with an existing ID returns the original public key; it does not rotate it. Record and pin the returned public fingerprint before preparing a package. A public-key metadata file is a publisher reference, not permission for remote data to alter App trust.

## Reviewed source to signed artifacts

```sh
python3 -B scripts/sign_package.py --source /path/to/reviewed-source --output /path/to/new-prepared-output --content-version 0.1.0 --sequence 2 --signer build/tools/els-course-sign --key-directory "$course_signing_dir" --key-id "$course_key_id" --channel pilot --expected-public-key-sha256 '<approved-64-character-public-fingerprint>'
```

This calls the existing reviewed/rights-aware package builder, checks the selected public fingerprint, then obtains a seal. The output contains `courses.zip`, `manifest.json`, `envelope.json` and `signed-artifacts.json`. It rechecks original manifest/payload bytes and signer metadata. A signature establishes publisher authority; actual payload decoding, teaching review, client capability and installation/recovery remain independent gates.

The lower-level `sign` command accepts `--manifest` and a new `--output`. It checks the public declaration header and bounds, refuses a private-key JSON accidentally selected as a manifest, and signs the original manifest bytes. It does not independently review or decode a payload. Neither command overwrites existing artifacts. If signing or acknowledgement fails, preserve the unsigned/public artifacts and inspect any existing envelope; do not infer that a write did not occur.

For versioned issuance, prefer the append-only [issuance journal](ISSUANCE.md) after preparing the unsigned output. It reserves the public version/sequence/artifact binding before signing and verifies the original envelope on an identical retry. The native `verify` command accepts `--manifest` and `--envelope` with the existing identity; it neither creates a key nor rewrites an artifact.

For an explicit personal draft preview, use the combined command with `--channel pilot --allow-drafts`. The builder keeps the real draft bytes and declares `course.pilot-draft.v1` with minimum renderer2; all content and media rights checks still apply. The native signer also refuses this capability under a stable identity or renderer1. The signature remains a publisher seal, not teaching approval. TestFlight1.0(21) rejects the new capability, and App preview support, official trust and online publication remain separate work. See [PACKAGES.md](PACKAGES.md).

CryptoKit signatures can differ when signing identical input again. Retry identity uses the original manifest digest, not byte equality of newly generated envelopes. Preserve the originally issued envelope. Follow [SIGNED_MANIFEST.md](SIGNED_MANIFEST.md) for the exact domain/context and the client's per-channel sequence rules. Publication must separately track issued releases and prevent conflicting reuse of a version/sequence; signing a local qualification fixture is not a channel release.

## Recovery evidence

The owner chose a local ignored key file as the current custody and reuse method. Copy a recovery file only into another private, ignored directory with0600 permissions, and compare the public fingerprint in a fresh process before using it. Selecting a verified recovery directory does not overwrite uncertain original files. Current evidence may establish local file-copy recovery; a separate-device disaster recovery result must be recorded independently if performed. Do not re-open the resolved storage-permission question for ordinary project use.

Implementation references: [Apple CryptoKit signing keys](https://developer.apple.com/documentation/cryptokit/curve25519/signing/privatekey), [signature behavior](https://developer.apple.com/documentation/cryptokit/curve25519/signing/privatekey/signature(for:)).
