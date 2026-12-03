# Complete-course production for personal App preview

Owner decision, 2026-12-03: prepare and distribute all1000 complete lessons before human approval. Preserve draft status, original rights, signed pilot distribution and existing learner data. Stable teaching publication remains separate.

Current checkpoint:100/400 individually authored and automatically checked lessons: daily-connections20, home-living20, food-dining20, shopping-services20 and city-transport20;25 at each A1/A2/B1/B2 level.42 dialogue,38 paged,20 illustrated. All100 include substantive input, bilingual support, language examples, answer rationales, guided production, oral practice, a different transfer situation and retrieval review.20 original data-based teaching diagrams (18 tables and2 route maps) are included. Human-reviewed:0. These100 are not yet distributed; the public pilot still contains the original4 format previews.

Source of truth: `authoring/*.json`, serialized to `lessons/*.md` by `scripts/compile_authored_lessons.py`. The compiler does not generate prose from titles. Authored material must pass `scripts/validate_authored_curriculum.py`; `--require-complete` rejects incomplete400 delivery. Exact and near-identical input reuse is rejected, but automated checks do not prove teaching effectiveness.

Verification: all100 serialize and pass the authored audit, including near-duplicate input checks;66 publisher/contract tests pass. The original20 and 20-diagram rendering were checked under shared build storage. Latest receipt: run-408a888c5c964117abef6b15e4b7dde1, exit0. This is a source/content checkpoint, not App installation or human teaching acceptance.

Next: author remaining15 categories, then build a new immutable400-lesson pilot version with sequence at least4, sign with the existing ignored project key, read back all public bytes, install through the App's fixed HTTPS update path and confirm all1000 are startable. Preserve original A/B releases and all private content, attempts, favorites, drafts and recordings. Do not close this production goal at100 lessons or after a repository-only check.
