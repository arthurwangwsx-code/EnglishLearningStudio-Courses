# 400-course formal publication — 2026-12-05

The owner explicitly requests normal published use before later feedback.
Publication and human teaching review are separate facts.

## Content and compatibility

- 400 substantive lessons; 20 categories × 20, with A1/A2/B1/B2 each 100.
- status: published; rights: original; explicit owner-authorized distribution license.
- humanReview: pending; human-reviewed count: 0; no invented reviewedBy.
- Content version 0.3.0, stable sequence 5, schema1 / renderer3.
- Required publication capability: course.published.v1. Renderer1/2 material remains readable.
- Revisions are fixed at pilot4 revision + 1. Recompiling does not increment them again.
- The 107 authored illustrations and their provenance/rights records are retained.

## Delivery

A new stable signing identity is separate from the existing pilot identity.
Old pilot A/B/0.2.0 assets, signatures, channel pointer and issuance journal are preserved.
The stable release has four exact assets: courses.zip, manifest.json, envelope.json and SHA256SUMS.txt.
The App pins the stable public key and includes the original signed envelope and ZIP.
The same verifier, staging, vault and atomic installation pipeline prepares the 400 lessons offline.
Each adult learner has its own installation and facts; child profiles use a separate native preschool curriculum.
Existing attempts, recordings, drafts, favorites and historical revisions remain in their original library.

## Curriculum scope

The public corpus contains 400 adult A1-B2 lessons. The App separately provides
20 original parent-and-child preschool lessons as native resources. These do not
increase the adult corpus count. Preschool completion records describe actual
participation, not demonstrated spoken-English mastery.

The signed release, stable-channel activation, App runtime qualification,
TestFlight availability and the owner's actual installation are separate facts.
Publication does not require inventing reviewer identities or waiting for later
teaching feedback.

## Verified in this implementation checkpoint

- 400 published, 0 draft in lessons/; 400 complete against the original plan.
- 87 tooling tests passed.
- 22 native signer checks passed, including independent Ed25519 verification.
- No human teaching review is claimed.
- Production signing completed for source 74e053f38bfb2681d584669ec34abd11ab09e812. The original manifest and envelope are retained in publisher/artifacts/courses-v0.3.0/ and the stable sequence5 intent/seal are in publisher/issued/.
- Public-key fingerprint: 5df45424a07247a91e5a37180aa595a8d253d5f9605f6bf50e6f77011081fb80. The previous pilot identity is unchanged.
- ZIP SHA-256: a3346a6e619498ff417f05392af1963595a08547376fba8f30f44e202a252b0f.
- Remote publication and readback completed. App runtime and TestFlight delivery remain separate until their own evidence is recorded.

## Actual remote publication

- Release: https://github.com/arthurwangwsx-code/EnglishLearningStudio-Courses/releases/tag/courses-v0.3.0
- GitHub release ID 470185231, draft=false, prerelease=false.
- Source 74e053f38bfb2681d584669ec34abd11ab09e812; publisher master c72018bee364dead957a0f41891ef4fd0a45cc60 is synchronized with origin and its curriculum CI succeeded.
- All four remote assets were downloaded through anonymous HTTPS and matched the retained original bytes. The public signature was independently verified from the read-back manifest and envelope.
- GitHub reports serverImmutable=false. The publisher preserves original tags/assets and uses a new revision/version for corrections; it does not claim a server-enforced immutable release.
- The App includes the original signed package and passes Swift compilation and both static/native bilingual checks. Bounded native, iPad and iPhone runtime qualification is complete; TestFlight delivery and the owner's actual installation remain separate.
- Original machine-readable publication evidence: [20261205-stable-publication.json](evidence/20261205-stable-publication.json). Its appNativeVerified=false and channelOpened=false are the truthful state at publication time, not a future acceptance claim.

The historical format-example validator counts examples/ only; its publishedLessons=0 is not a count of this corpus.
The authoritative content audit is:

    python3 -B scripts/validate_authored_curriculum.py --require-complete

## Native App qualification and stable pointer

| Component | Actual result | Provenance |
|---|---|---|
| Native migration, installation, profile/data/audio isolation and navigation contracts | 174 passed, 0 failed, 1 exact filesystem-condition skip out of 175 | profiles197-v7, unchanged App/native/dependency bytes |
| Actual iPad multiwindow behavior and scene cleanup | 1 passed, 0 failed/skipped | profiles197-v7 and its retained original UI runner |
| iPad course discovery, real400 grammar, child participation, rename and third learner | 9 passed, 0 failed/skipped | profiles197-v9, newly compiled UI runner |
| iPhone learner scenarios | 4 passed, 0 failed/skipped | profiles197-v10, same build and new runner as v9 |
| TestFlight publisher contracts and actual task admission | 37 tests passed; actual admission check passed | profiles197-v9 original ispec receipts |

Only two UI test source files changed after the retained v7 checkpoint. App,
native tests and all non-UI product bytes remained identical. The original v7
learning-UI failure and v8 configuration rejection remain failed records.
The exact generated configuration difference is one missing Markdown coverage
report row; v9 and v10 actually execute from the complete frozen v7 template,
with all five rows, through runfiles in the current Products directory. New and
old UI runner identities and original results are kept separately.

The sole native skip applies to case-insensitive filesystem aliases on a
case-sensitive test volume. Existing simulator screenshots still show missing
Chinese glyphs while compiled bilingual resources and accessibility strings are
valid; physical-device typography, real voice and teaching outcomes are not
claimed by this functional qualification.

The original signed envelope is used verbatim for `channels/stable.json`.
[Stable-channel evidence](evidence/20261205-stable-channel.json) records the
activation and the exact qualification sources; no new signing operation or
replacement of the published0.3.0 assets is involved. The previous pilot pointer
is preserved byte for byte. TestFlight1.0(25) delivery is tracked separately by
the private App project.

App source, keys and all personal learner data remain outside this public content repository.
