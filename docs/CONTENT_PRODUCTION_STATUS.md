# Complete-course production for personal App preview

Owner decision, 2026-12-03: prepare and distribute all400 complete lessons before human approval. Preserve draft status, original rights, signed pilot distribution and existing learner data. Stable teaching publication remains separate.

Current checkpoint:40/400 individually authored and automatically checked lessons: daily-connections20 and home-living20;10 at each A1/A2/B1/B2 level.16 dialogue,16 paged,8 illustrated. All40 include substantive input, bilingual support, language examples, answer rationales, guided production, oral practice, a different transfer situation and retrieval review.8 original data-based teaching diagrams are included. Human-reviewed:0. These40 are not yet distributed; the public pilot still contains the original4 format previews.

Source of truth: `authoring/*.json`, serialized to `lessons/*.md` by `scripts/compile_authored_lessons.py`. The compiler does not generate prose from titles. Authored material must pass `scripts/validate_authored_curriculum.py`; `--require-complete` rejects incomplete400 delivery. Exact and near-identical input reuse is rejected, but automated checks do not prove teaching effectiveness.

Verification: all40 serialize and pass the authored audit, including near-duplicate input checks;66 publisher/contract tests pass. The original20 and upgraded8-diagram rendering were checked under shared build storage. Latest receipt: run-fa0ddf474e114dcea7836ce83e734025, exit0. This is a source/content checkpoint, not App installation or human teaching acceptance.

Next: author remaining18 categories, then build a new immutable400-lesson pilot version with sequence at least4, sign with the existing ignored project key, read back all public bytes, install through the App's fixed HTTPS update path and confirm all400 are startable. Preserve original A/B releases and all private content, attempts, favorites, drafts and recordings. Do not close this production goal at40 lessons or after a repository-only check.
