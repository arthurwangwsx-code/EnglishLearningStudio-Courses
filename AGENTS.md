# Course repository workflow

- Latest owner decision2026-12-05: publish all400 completed lessons as ordinary stable content for immediate use; human teaching review is not a publication prerequisite. Add explicit published state without inventing reviewedBy, keep actual review pending, and preserve original lessons/signatures and learner data. Create a new immutable stable release with increased revisions and compatible App trust/renderer; do not rewrite the existing pilot releases. Add original age3 parent-child material to an independent curriculum for isolated learner profiles. This replaces older draft-only/pilot-only and human-review-before-stable restrictions below; license, meaningful content, integrity, immutable signing and data preservation remain required. App public App Store submission remains outside this content publishing decision.

- Latest owner decision2026-12-03: author all20 categories with at least20 complete lessons each and distribute all400 to the owner's App before waiting for human approval or teaching review.20 lessons is a production checkpoint, not completion. Keep metadata draft and use the already-authorized signed pilot channel; stable teaching release and public App publication remain separate. Real lesson bodies, rationale-backed exercises, productive transfer, review and meaningful licensed/original illustrations remain required. Never fabricate reviewedBy or count titles/templates as authored lessons.

- Owner clarification2026-12-03: existing real-time speech is working and does not need another voice regression for this delivery. Focus on complete courses, authenticated content delivery and retained learner data. Do not run the historical regional-voice recipe or invent a voice-test PASS; retain any skipped voice verification as owner-waived.

- Use master for serial development. Do not create/switch feature branches, worktrees or copy checkouts.
- This is a separate public original-course repository, never an application-source mirror.
- Do not upload credentials, private lessons, learner records, recordings or third-party course/media assets.
- A planned title is not a published lesson. Keep draft, editorial review and released status distinct.
- Run `python3 -B scripts/validate.py` and `python3 -B -m unittest discover -s tests` before each commit.
- Never turn schema examples into a stable content release without full review, rights declaration, compatible App renderer and install/rollback evidence.
- Public technical support and feedback: arthur.wang.wsx@gmail.com.
- User decision2026-12-02: project course-signing private keys may be kept in the explicitly Git-ignored `.local/course-signing/` directory (0700 directory,0600 files), including the App canonical's directory passed at runtime. Reuse the existing key for future authorized project signing without repeated permission questions. Commit only tools, public keys and redacted receipts; never overwrite an existing identity, commit the private file or interpret this as authorizing private-key publication.
