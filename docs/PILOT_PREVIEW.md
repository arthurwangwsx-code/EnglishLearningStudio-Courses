> Historical A/B four-format pilot. The new400-course0.2.0/pilot4 delivery is tracked in [FULL400_PILOT.md](FULL400_PILOT.md); original A/B bytes and evidence remain unchanged.

# Four-lesson personal pilot preview

This preview lets the project owner test the existing native course renderers and independent content updates. It contains the four original draft examples, not the 400 planned lessons or a reviewed curriculum. No independent teaching review is claimed.

| Stable lesson ID | Preview | Native presentation |
|---|---|---|
| food-dining-002 | Ordering a drink and a snack | Dialogue |
| grammar-patterns-001 | Introducing yourself with be | Paged grammar |
| workplace-collaboration-003 | Finding your way around the office | Illustrated interaction |
| email-messaging-008 | Agreeing a reply deadline | Paged reading and writing |

Preparation copies only these lesson bytes and the one explicitly referenced office illustration into a temporary package source. It never packages this checkout, App source, keys, learner data or recordings. The manifest retains the real lesson IDs, revisions and `draft` status, declares `course.pilot-draft.v1`, and requires renderer2. Stable preparation rejects these drafts. TestFlight1.0(21) cannot consume this preview capability; a supporting App build is required.

The project owner has authorized original course content and media to be distributed through the official EnglishLearningStudio course repository for the owner's personal pilot. This includes downloading, caching and displaying the draft lessons and office illustration in the App. No general open-content or third-party redistribution license is selected. The illustration was generated without third-party reference media; its exact bytes and generation record are in [the provenance record](../assets/office/office-floor-plan-v1.provenance.json). The explicit package media declaration is [pilot-media-licenses.json](../publisher/pilot-media-licenses.json). These distribution facts do not constitute teaching approval or identify a legal publisher.

Version A is published as the0.1.0 pilot prerelease/sequence2, using the four source examples unchanged. Version B is published as the0.1.1 pilot prerelease/sequence3. Email lesson revision2 adds a reply checklist and changes the current message to Thursday as the reply deadline, Friday at eleven in Room C as the event. The comprehension answer, explanation and writing reference are updated together. It remains a draft with its own source commit and release. Preserve A's source, original ZIP, manifest and envelope. Prepare A/B through the [issuance journal](ISSUANCE.md); do not reserve a sequence until the exact artifact bytes and source commit are fixed. Draft versions of the same four IDs count as four drafts, not eight completed lessons.

Online acceptance remains separate: anonymous HTTPS to the fixed official source, original signature verification, A→B→repeat B→local rollback A in one App build, and preserved learner facts/media across process restart and interruption. Neither a local package nor a GitHub release establishes this acceptance. Keep stable closed and report actual TestFlight upload/processing/distribution independently.

Feedback: arthur.wang.wsx@gmail.com.

Both releases and all original asset hashes have [GitHub readback evidence](evidence/20261203-pilot-github-publication.json). The pilot channel pointed to original B during A/B qualification; it now advances to the original full4000.2.0/pilot4 envelope. Original A and B release assets remain unchanged. Stable remains closed; the fixed public HTTPS update flow now has scoped native-client evidence. Later new pilot content needs sequence5 or higher; retain the issued2/3 records.

The owner's native simulator client passed A download, B update, repeat check, saved-A rollback and restart in one App build, including process kills before and after B's authoritative write. Original synthetic learner facts and AAC bytes remained intact; this did not upload learner bodies or audio. See [the redacted client receipt](evidence/20261203-pilot-native-client-updates.json). This qualifies the update path, not full lesson integration, physical-device audio or teaching quality. The existing content validator retains its conservative full-integration=false status. Owner-only TestFlight1.0(22) has passed Apple processing and is assigned to the one-tester personal internal group (VALID / INTERNAL_ONLY / IN_BETA_TESTING). This does not establish that this specific build has been installed or physically tested.
