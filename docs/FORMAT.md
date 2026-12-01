# Course Markdown contract v1 — DRAFT

This contract is a proposal and three format fixtures, not a supported format in the current App. Stable publication remains disabled until the client renderer, updater and editorial gates pass.

UTF-8 `.md` is the authored source. A standard Markdown title and editorial prose surround one `els-meta` JSON fence and ordered `els-block` JSON fences. Markdown text inside `text.markdown` uses the existing native Markdown renderer. JSON avoids implicit YAML types and a second parser dependency. An authoring tool may produce these fences later. Do not run embedded code, HTML, JavaScript, remote templates or arbitrary directives. The current local validator checks format fixtures, not the complete security of a future App importer.

## Stable identity and evolution

- `schemaVersion`: protocol version; v1 here. `minRendererVersion`: capability version, distinct from App marketing/build numbers. Current App renderer support for this contract is **not implemented**.
- `id`: durable global course ID, independent of path, display title, author order or file hash. Lowercase letters, digits and hyphens; 1–96 characters. Official and private imports have separate namespaces.
- `revision`: monotonically increasing integer for the lesson. Never reuse a revision with different bytes. Package content version, lesson revision and schema version are different concepts.
- `categoryId`: references the catalog's data-driven category registry, not a Swift enum. Level, topic and skill are independent facets. v1 target levels A1/A2/B1/B2 are editorial targets, not measured ability.
- `title`, `titleEnglish`, `minutes`, `objectives`, `skills`, `presentation`, `status`, `rights`: declared in every example. `presentation` is `dialogue`, `paged` or `illustrated`; it selects a native presentation, not executable behavior.
- `status` is `draft` or `reviewed`; a stable release additionally needs a real review record, reviewer identity and explicit rights/license declaration. Public visibility is not a redistribution license.
- Unknown required block/capability: refuse activation and retain the installed version. Optional extensions can be ignored only when no required task, answer, reference or completion rule depends on them. The prototype validator rejects all unknown block kinds conservatively.
- Additive optional fields go in `extensions`; semantic breaking changes need a new protocol/renderer. Preserve old supported renderers across an agreed compatibility window.

## Native block vocabulary

| Kind | Content | Learning evidence |
|---|---|---|
| text | Markdown explanation or reading | Exposure only; never correct/mastered automatically |
| dialogue | Stable role IDs, stable turn IDs, English and Chinese | Reuses continuous listening, shadowing and role practice |
| grammar | Rule, original examples and contrasts | Explanation only; paired application tasks provide evidence |
| choice | Prompt, stable choices, correctChoiceId, explanation | Answer plus support conditions and attempt identity |
| speaking | Prompt, successCriteria, optional referenceTurnIds | Audio-only fact unless an independently qualified assessment exists |
| illustration | Package-relative image, meaningful alt text | Paired tasks determine evidence; viewing an image is not mastery |

`id`, `type`, `page` and `required` are explicit on every block. Page numbers are contiguous 1–20. Blocks and turns have unique IDs; every role/turn/answer reference resolves. v1 defaults: ≤1 MiB Markdown, ≤64 blocks, ≤80 turns per dialogue, ≤8 roles, ≤1200 characters per spoken turn. Future App checks AST depth/node count as well as bytes. These are initial limits to verify, not measured capacity claims.

The existing App has choice/fillBlank/dictation/retelling exercises. v1 adapters must preserve their grounded answers and fact semantics. Fill-blank, dictation, ordering and additional interactions need explicit typed extensions and qualified renderers; arbitrary Markdown is not guessed into a graded exercise.

## Media and speech

Only package-relative `assets/...` image paths in this proposal; PNG/JPEG/WebP after checked decode, byte/dimension bounds and content hash. Reject absolute paths, traversal, symlinks, remote trackers and executable SVG/HTML. Draft illustration fixtures may specify `asset: null` and a visual brief; a stable release cannot. Every shipped image needs alt text and rights. TTS is the default for lightweight delivery, with stable role voice hints mapped to available authorized providers; never ship personal provider keys. Optional reference audio later uses the same role/turn IDs and declared asset metadata. Learner recordings never enter this repository or content cache.

## Completion and quality

Each lesson has a concrete can-do objective, meaningful input, a teachable language point, comprehension with rationale, productive transfer and review. Not every activity is a dialogue. Review challenges count as distinct lessons only with a new task, situation and feedback. Editorial review must check natural English, level, Chinese meaning, unambiguous answers, cultural context, accessibility and rights. Neither JSON validation nor generated lesson count proves teaching quality.

See the [three examples](../examples/) and [400-topic plan](../planning/CURRICULUM.md). The illustration example is deliberately incomplete art, clearly marked draft. Run the validator and its negative tests before modifying the contract.
