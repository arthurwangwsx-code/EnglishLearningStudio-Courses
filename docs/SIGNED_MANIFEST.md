# Signed manifest envelope v1 — client qualification contract

This is the native verifier's signed-envelope contract. Production identities are pinned explicitly by repository, key ID and channel; test keys never become production trust roots. Renderer3 adds course.published.v1 with an independently scoped stable key. The authored corpus contains 400 published lessons, with human review still pending; the four examples remain draft fixtures. Signature, remote publication and actual App activation are separate evidence, recorded in [the current release contract](PUBLISHED_RELEASE.md).

The signature uses Ed25519. A locally configured public key is scoped to a numeric repository ID and channels (`stable`, `pilot`). Remote data cannot add keys, change trust roots, or authorize rotation. This repository's numeric ID is `1479453367`. The owner chose a Git-ignored private-key file for current custody and authorized future project reuse without repeated confirmation. See [SIGNING.md](SIGNING.md) for the producer and recovery checks. Do not commit private bytes or treat this choice as enabling a channel, remote trust or automatic key rotation.

## Envelope

UTF-8 JSON, at most 3 MiB. Exactly these fields are required; unknown or duplicate keys (including escaped aliases) are rejected:

| Field | Contract |
|---|---|
| `formatVersion` | Integer `1` |
| `algorithm` | String `Ed25519` |
| `repositoryID` | Positive numeric repository ID, matching the pinned source |
| `channel` | `stable` or `pilot`, matching the requested channel and key scope |
| `keyID` | 1–96 lowercase ASCII ID characters: starts with a letter, then letters, digits or `-` |
| `manifestBase64` | Exact manifest bytes, standard canonical Base64; no whitespace |
| `signatureBase64` | Exact 64-byte Ed25519 signature, standard canonical Base64 |

The signed message is this UTF-8 prefix, followed immediately by the **original manifest bytes**:

```text
ELS-COURSE-MANIFEST-SIGNATURE-V1
repositoryID:<positive decimal ID>
channel:<stable or pilot>
keyID:<lowercase ASCII ID>
manifestBytes:<decimal byte count>
```

Every prefix line ends in LF, including the `manifestBytes` line. No blank line is inserted before the manifest. No JSON canonicalization, whitespace trimming or newline changes are permitted after signing. A semantically equivalent re-encoding has a different signature. Context values cannot contain the prefix delimiters. The fixed domain/version, source, channel, key label and byte count all participate in the signature.

The client authenticates the exact bytes before interpreting the manifest. A valid signature establishes publisher authority for the declaration, **not** payload integrity, editorial approval, an installation receipt or a completed download.

## Manifest declaration

At most 2 MiB. Both format1 and format2 require:

`formatVersion`, `repositoryID`, `contentVersion`, `sequence`, `schemaVersion`, `minRendererVersion`, `packageSHA256`, `packageBytes`, `maximumUnpackedBytes`, `lessons`, `assets`.

Format2 additionally requires a nonempty, unique `requiredCapabilities` array (at most 32). Format1 rejects that extra field. `schemaVersion` is currently 1, renderer versions 1 and 2 are supported by the new verifier. A new component still needs a supporting App build; metadata cannot supply executable functionality.

Capabilities introduced in renderer1: `course.text.v1`, `course.dialogue.v1`, `course.grammar.v1`, `course.choice.v1`, `course.speaking.v1`, `course.illustration.v1`. Renderer2 adds `course.reading-choice.v1` (explicit choice-skill overrides) and `course.writing.v1`. Declaring a capability newer than the minimum renderer, an unknown required capability or a newer protocol fails compatibility. Actual lessons must still pass their native codecs; format2 payload validation must check its feature declarations, while legacy format1 must stay within its declared renderer.

The publisher now supports `course.pilot-draft.v1` for explicitly requested personal draft preparation, format2 and minimum renderer2 only. It requires the authenticated `pilot` channel; a stable signature cannot admit it. Clients must use that authenticated context during initial payload validation, persisted-version revalidation and backup restoration, and visibly identify unaudited drafts. TestFlight1.0(21) rejects this unknown capability; the App implementation and qualification are still pending. Declaring renderer2 alone does not make an older renderer2 client compatible. Reviewed-only packages need not declare this capability.

`contentVersion` is three decimal components, 1–4 digits each. `sequence` is a positive integer. Lesson IDs are unique; lesson paths are exactly `lessons/<id>.md`, each 1 byte–1 MiB with exact SHA-256 and a positive revision. Assets are checked relative image paths with exact hash, byte count, media type and license; each is at most 8 MiB. Paths are checked for case/Unicode aliases. Compressed package limit is 100 MiB, declared unpacked limit is 256 MiB, and declared content must fit that limit. These are declaration admission limits; bounded download, archive traversal/symlink rejection, actual decoding, rights review and atomic activation are additional installation gates.

The payload layout and unsigned build command are specified in [PACKAGES.md](PACKAGES.md). The App's staged-content validator must still check exact bytes and native media/content contracts before installation.

## Replay, rollback and publication

The future installer persists the highest authenticated sequence and manifest digest per repository/channel. Lower remote sequences fail; equal sequence plus different manifest bytes fails; identical sequence and digest permits a retry. Explicit local rollback selects a previously verified immutable package without lowering this remote checkpoint or restoring an old learning database. Changing outer envelope whitespace or resigning identical manifest bytes is not a new content version.

A stable release requires reviewed original/licensed lessons, exact payload hashes, media rights, the compatible signed declaration and client installation/recovery/rollback evidence. Do not create a stable release, channel pointer or workflow secret merely because the signature contract or its synthetic tests pass.
