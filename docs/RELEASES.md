# Content version and update lifecycle

Current direction (2026-12-05): all 400 authored lessons are owner-authorized published content. Release 0.3.0 / stable5 is being issued and qualified with renderer3; its signed package is also bundled for automatic offline preparation in each adult learner profile. Human teaching review remains pending. [PUBLISHED_RELEASE.md](PUBLISHED_RELEASE.md) is the current acceptance and evidence entry. Later paragraphs describing pilot A/B or TestFlight21 retain historical context and do not limit this authorization.

## Independent version axes

1. App build: native functionality and component implementation; delivered through TestFlight/App Store.
2. Renderer/protocol: supported data and interaction capabilities; new required functionality needs an App update.
3. Content release: e.g. `courses-v1.0.0`, immutable lesson/asset/catalog snapshot; normal teaching-content updates within supported capabilities need no App release.
4. Lesson revision: increases when a particular lesson changes; records retain the old exact revision.

Published or reviewed revisions with explicit rights can enter stable packages. Draft examples and planning titles are not finished lessons. Published does not mean human reviewed. Release assets are exact signed artifacts; do not move tags or replace published bytes. Corrections use a new content version and new lesson revisions. The stable pointer selects a known release and monotonic sequence.

A future manifest includes repository numeric ID, content/schema version, minimum renderer, capabilities, release sequence, declared lesson/asset counts, HTTPS asset URLs, byte sizes, SHA-256, release notes and signature/key ID. A digest detects byte corruption; it does not authenticate a maliciously replaced manifest. Production trust must include a pinned content-signing public key and verified manifest, with explicit key custody and rotation design before enabling stable downloads. GitHub CLI release attestations can help release validation but are not a substitute for implementing client verification.

The native verifier contract is specified in [SIGNED_MANIFEST.md](SIGNED_MANIFEST.md), including exact signed bytes, renderer2 declarations and scoped sequence checks. Personal TestFlight1.0(21) includes the qualified local package/Store installation and rollback engine; official trust/downloads and real remote recovery are not enabled. These local checks do not enable a stable channel.

An unsigned deterministic payload can now be prepared with [build_package.py and the ZIP profile](PACKAGES.md). Building does not sign, publish or activate a release. Draft examples are ineligible for the default/stable path; explicit pilot draft preparation preserves their actual status and requires the new `course.pilot-draft.v1` capability. This is not supported by TestFlight1.0(21) and does not open a channel.

The [local signing tool](SIGNING.md) reuses the owner's Git-ignored private-key file. Its public identity record does not remotely configure App trust. The combined `sign_package.py` entry requires an explicit public fingerprint and published or reviewed source by default, with a separate explicit pilot-only draft option. It emits only signed-not-published artifacts. Ordinary project signing no longer waits for a keychain/recovery-location confirmation. The append-only [issuance journal](ISSUANCE.md) binds prepared artifacts to a source commit, version and sequence before signing; identical retries verify the retained original envelope.

Historical pilot A0.1.0/sequence2 was issued from source d4ef802 and B0.1.1/sequence3 from44198d2. A retains email revision1; B uses revision2 with the reply checklist and coherent changed details. Both packages contain the same four draft IDs, not additional completed lessons. Both original packages were published as pilot prereleases, with the original ZIP, manifest, envelope and SHA256SUMS downloaded and compared byte-for-byte. Public-key signature verification also passed independently. See [publication evidence](evidence/20261203-pilot-github-publication.json). GitHub reports server-side immutable=false; the publisher retains original artifacts and never replaces published bytes. Later App HTTPS and channel acceptance is recorded in the full400 delivery documents; those old publication receipts are not current App qualification.

The [foreground download contract](DOWNLOADS.md) defines fixed official locations, redirect/response limits and cancellation. Its staged result is not an active installation, and production channels remain unprovisioned.

## Client transaction

`check metadata → compatibility/trust/space check → user downloads chosen units → staging → bounded decode + all references/hashes validated → create immutable installed revision → atomic active-version switch`.

- On first install, a small packaged starter catalog and starter lessons work offline. The complete 400-topic catalog can be bundled as small metadata; bulk lesson text, illustration and reference audio are downloaded on demand. Existing 12 App lessons keep their identities and remain accessible.
- Offline, HTTP 404/429, timeout, interrupted download, corrupt file, unsupported block or insufficient space: retain last usable version and show a recoverable status. Never clear learning data to repair a content update. Use ETag/TTL for metadata and avoid polling per card.
- Start with public anonymous HTTPS reads; no GitHub login, access token or private-repository access is required. Domain/repository/redirect policy and response limits are enforced by the client. No arbitrary URL HTML execution.
- Pin the course revision for an active learning session. New releases take effect after the current lesson exits; background tasks cannot silently swap a user's active material.
- Identity is `(source namespace, course ID, lesson revision, block/turn ID)` mapped into existing source/revision and learning journal semantics. Reinstalling the same hash/version is idempotent. Updates do not generate duplicate courses/attempts, overwrite user edits or reset favorites.
- Historical attempts, recordings and sealed sessions retain exact old revisions. A changed exercise does not inherit a correct answer or mastery. Cosmetic carry-forward requires explicit tested mapping. Retired catalog entries remain in history; actual source revocation still stops unauthorized playback.
- Content rollback changes the selected material, never rolls back the learning database. Keep active/read-pinned revisions and minimum historical text needed for evidence. Media cache eviction cannot delete learner recordings. Backups retain revision facts and learner data independently of remote availability.

## Release gate

| Gate | Required evidence |
|---|---|
| Contract | IDs, schema, all references, typed blocks, bounds, asset checks and versions pass |
| Content | Complete objectives/input/practice/answers/rationale/transfer; explicit media/content rights; truthful human-review status |
| Rendering | All three native presentations, captions, accessibility and offline fallback qualified |
| Update | Upgrade, duplicate install, interruption, corrupt media, unknown capability, source withdrawal and rollback preserve facts |
| Personal beta | App build supporting the renderer installed via TestFlight; an independent content-only update is seen without reinstalling the App |
| Stable | Owner publication authorization + immutable artifacts + signatures/hashes + compatibility + trusted channel pointer |

CI currently runs contract validation only, on push/PR with read-only permissions. It does not publish content packages or claim editorial review. Release automation and App integration are subsequent work.

Sources: [GitHub release integrity](https://docs.github.com/en/code-security/how-tos/secure-your-supply-chain/secure-your-dependencies/verify-release-integrity), [Apple review software requirements](https://developer.apple.com/app-store/review/guidelines/#software-requirements). The design keeps remote updates to content interpreted by already-shipped native components; it is not a promise of App Review approval.
