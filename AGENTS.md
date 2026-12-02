# Course repository workflow

- Use master for serial development. Do not create/switch feature branches, worktrees or copy checkouts.
- This is a separate public original-course repository, never an application-source mirror.
- Do not upload credentials, private lessons, learner records, recordings or third-party course/media assets.
- A planned title is not a published lesson. Keep draft, editorial review and released status distinct.
- Run `python3 -B scripts/validate.py` and `python3 -B -m unittest discover -s tests` before each commit.
- Never turn schema examples into a stable content release without full review, rights declaration, compatible App renderer and install/rollback evidence.
- Public technical support and feedback: arthur.wang.wsx@gmail.com.
- User decision2026-12-02: project course-signing private keys may be kept in the explicitly Git-ignored `.local/course-signing/` directory (0700 directory,0600 files), including the App canonical's directory passed at runtime. Reuse the existing key for future authorized project signing without repeated permission questions. Commit only tools, public keys and redacted receipts; never overwrite an existing identity, commit the private file or interpret this as authorizing private-key publication.
