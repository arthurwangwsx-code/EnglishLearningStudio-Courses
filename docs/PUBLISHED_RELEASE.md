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

## Verified in this implementation checkpoint

- 400 published, 0 draft in lessons/; 400 complete against the original plan.
- 87 tooling tests passed.
- 22 native signer checks passed, including independent Ed25519 verification.
- No human teaching review is claimed.
- Production signing completed for source 74e053f38bfb2681d584669ec34abd11ab09e812. The original manifest and envelope are retained in publisher/artifacts/courses-v0.3.0/ and the stable sequence5 intent/seal are in publisher/issued/.
- Public-key fingerprint: 5df45424a07247a91e5a37180aa595a8d253d5f9605f6bf50e6f77011081fb80. The previous pilot identity is unchanged.
- ZIP SHA-256: a3346a6e619498ff417f05392af1963595a08547376fba8f30f44e202a252b0f.
- Remote readback and App delivery will be recorded below after they actually complete.

The historical format-example validator counts examples/ only; its publishedLessons=0 is not a count of this corpus.
The authoritative content audit is:

    python3 -B scripts/validate_authored_curriculum.py --require-complete

App source, keys and all personal learner data remain outside this public content repository.
