# Complete-course production for personal App preview

Owner decision, 2026-12-03: prepare and distribute all800 complete lessons before human approval. Preserve draft status, original rights, signed pilot distribution and existing learner data. Stable teaching publication remains separate.

Current checkpoint:80/400 individually authored and automatically checked lessons: daily-connections20, home-living20, food-dining20 and shopping-services20;20 at each A1/A2/B1/B2 level.34 dialogue,30 paged,16 illustrated. All80 include substantive input, bilingual support, language examples, answer rationales, guided production, oral practice, a different transfer situation and retrieval review.16 original data-based teaching diagrams are included. Human-reviewed:0. These80 are not yet distributed; the public pilot still contains the original4 format previews.

Source of truth: `authoring/*.json`, serialized to `lessons/*.md` by `scripts/compile_authored_lessons.py`. The compiler does not generate prose from titles. Authored material must pass `scripts/validate_authored_curriculum.py`; `--require-complete` rejects incomplete400 delivery. Exact and near-identical input reuse is rejected, but automated checks do not prove teaching effectiveness.

Verification: all80 serialize and pass the authored audit, including near-duplicate input checks;66 publisher/contract tests pass. The original20 and 16-diagram rendering were checked under shared build storage. Latest receipt: run-fb4ff5cd22b94e1c8b31c32e41352e57, exit0. This is a source/content checkpoint, not App installation or human teaching acceptance.

Next: author remaining16 categories, then build a new immutable400-lesson pilot version with sequence at least4, sign with the existing ignored project key, read back all public bytes, install through the App's fixed HTTPS update path and confirm all800 are startable. Preserve original A/B releases and all private content, attempts, favorites, drafts and recordings. Do not close this production goal at80 lessons or after a repository-only check.
