# Immutable issuance journal

Course publication reuses the owner's existing signing identity from a Git-ignored project directory. The journal contains public artifact bindings, never a private key. Issuing locally does not create a Release, change a channel, enable App trust or approve a lesson for teaching.

## Prepare once, reserve, then seal

Build a new immutable output directory with `scripts/build_package.py`. Select `--channel pilot --allow-drafts` only for an explicit personal draft preview. Default and stable preparation accept published or genuinely reviewed content with explicit distribution rights; publication does not invent a human reviewer. Include the explicit media-license map when required. Record the actual source commit and approved public fingerprint before issuance.

```sh
python3 -B scripts/issue_package.py validate-ledger --ledger publisher/issued
python3 -B scripts/issue_package.py issue --prepared /absolute/prepared-output --ledger publisher/issued --signer /absolute/build/tools/els-course-sign --key-directory "$course_signing_dir" --key-id "$course_key_id" --channel pilot --expected-public-key-sha256 '<approved-public-fingerprint>' --source-commit '<40-character-source-commit>'
```

Use the complete shared build-storage gate for the preparation, native tool and evidence pipeline as described in [SIGNING.md](SIGNING.md). The key directory is the previously authorized ignored directory, not a file to add to this repository. `public`, `sign` and `verify` refuse a missing identity instead of creating or rotating it.

Before invoking `sign`, the issuer holds an exclusive local lock and writes an append-only `<channel>-<sequence>.intent.json` binding the repository, channel, key fingerprint, version, source commit and original manifest/payload digests. Filenames use twenty decimal sequence digits. The final `.seal.json` binds that intent to the original envelope digest. Both records are public and belong in Git; `.issuer.lock` is ignored.

Sequence numbers increase within each channel. Reusing an existing sequence requires an identical intent. A version cannot be reissued with a new sequence in the same channel. Promotion across channels may use the same version only with the identical payload; its channel-specific manifest and seal are separate. The offline qualification reservation at pilot sequence1/version0.0.1 is not an online release: start online pilot issuance at sequence2 or later.

## Recover without replacing originals

If the acknowledgement was lost after signing, run the identical command against the same prepared directory and intent. The issuer verifies the existing envelope and never signs over it. Native verification checks the original manifest bytes, Ed25519 signature and repository/channel/key context; Python also checks the strict envelope shape and payload binding. This is publisher verification, not client admission or teaching review.

If a seal receipt exists but the original envelope is missing, recover the original from a verified retained artifact. Do not remove the receipt or sign another envelope. Preserve partial, conflicting or corrupt artifacts for diagnosis. A busy issuer lock means another writer owns issuance; do not delete its lock or race another process.

`validate-ledger` is read-only and runs in CI. It checks intent schema/filenames, version consistency and seal-to-intent bindings. It does not fetch releases, verify remote bytes or claim publication. Before publishing, compare all original artifacts and the source commit, then separately record GitHub readback, App installation, rollback and learner-data preservation.
