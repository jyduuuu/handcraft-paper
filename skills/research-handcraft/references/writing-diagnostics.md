# Writing diagnostics: reader clarity and author voice

Read this reference when the user asks about naturalness, AI-like prose, or a passage that is difficult to follow. It supplements [project-specific cases](manuscript-cases.md); it does not replace the target paper's evidence or the user's current direction.

## Diagnose the actual reading problem

The user shared the Zhihu answer [“如何将 ChatGPT 写的论文修改到没有 AI 痕迹?”](https://www.zhihu.com/question/625134453/answer/2098338984145446167) as a process reference; a local text snapshot is [saved here](</Users/dujiayi/Documents/Codex/2026-12-16/skill-skill-harness/work/zhihu_2098338984145446167.txt>). Its author's definition of “AI traces” is a reader stumbling or rereading, rather than detector performance. Treat this as that author's framing, not a verified general definition or a confirmed personal rule from the user.

Borrow the useful editing loop, not the source author's style rules: locate the exact line where a reader, author, or reviewer gets stuck; make the smallest repair that resolves it; name the underlying problem only if the example supports a reusable category; then check the relevant passage or manuscript for that same reader-level problem. Generalize by the reason a reader got stuck, not by matching the same token everywhere. A pattern count or script can surface candidates, but a person must decide whether each instance harms meaning.

Potential reader-friction signals include a comparison missing its comparator, a referent that is too far away, a sentence carrying multiple unrelated results, compressed syntax that invites a wrong first parse, shifting names for one concept, a paragraph that narrates its own writing rather than advancing the research, repeated sentence shapes, empty signposting, and polished abstraction that hides who did what. These are questions to investigate, not a ban list.

The shared answer itself warns that a contrast can carry a real limitation, a hedge can preserve an untested hypothesis, and more polishing can make a claim sound stronger than the author's evidence. Therefore, keep meaningful negatives, uncertainty, field terms, and the author's own wording when they do their job. Do not automatically remove colons, dashes, `rather than`, passive voice, hedges, metaphor, or first person. Its bans and protected categories came from one HCI dissertation and belong to that author's workflow; apply any as a hard boundary only when this user or project has adopted it.

For a document-wide or consequential editing pass, re-read each changed paragraph and the one before it, rerun relevant limits and consistency checks, then do one unstructured read to catch problems the checklist missed. Earlier fixes can create new ones. If two checks conflict, return to why each exists and judge the current sentence in context; a checklist is a guide, not a conflict-resolution rule. Keep the before/after text and reason when the user requests tracked decisions or the pass is broad enough that individual changes need to be reversible. Do not create a log for a routine one-line edit.

## Make a polish pass substantive and reversible

Begin with the intended reader, passage role, and current project decisions. Identify whether a difficult sentence hides an unresolved argument or is simply hard to parse. For an introduction or whole-paper pass, use [literature and position](literature-and-position.md) when the field account or research logic needs work; better-sounding wording cannot supply that work.

Read once as a new reader before scanning for patterns. For each consequential candidate, name what the reader cannot identify, compare, or infer; check it against the source and data; then revise at the useful scale. Explain a scientific limitation in concrete terms instead of replacing it with generic claims of precision, rigor, innovation, or importance. An unsourced passage describing supposed “AI traits” is a [claim to inspect](material-intake.md#unsourced-ai-prose), not a reliable guide to the current text.

Keep the comparison, conditions, unit, numerical meaning, uncertainty, and hypothesis status intact. Splitting a sentence must not detach an “untested” qualifier; shortening a caption must not remove what the reader needs to interpret the figure. During polish, report a substantive issue with a research question or interpretation separately rather than silently changing it. In an authorized research rethink, the question itself can be challenged. Quotations remain exact, numerical changes need checked evidence, and protected author passages follow the actual project brief; the outside writer's personal freeze list is not a universal ban.

For a broad pass, preserve recoverable before/after changes and reasons in the existing revision mechanism, review the changed paragraph and its neighbors, check terminology and affected text/figure claims, and rerun applicable limits. Then read through without the pattern list. Reading aloud can expose rhythm or parsing problems when the author finds it useful; a silent agent read is not a human read-aloud or author acceptance. Scripts and outside reviewers supply candidates. Read the alleged problem in context, verify it, and retain the reason for accepted, partial, or rejected consequential comments. Repeatedly rewriting an awkward passage calls for returning to the author's meaning, not adding more surface rules.

## Apply the user's established boundaries

- The user wants an evidence-supported contribution stated fully: do not inflate it, and do not make the work sound worse by deliberate negative framing.
- Avoid full rewrites when the user asks for optimization or a local edit. Identify the smallest useful change, then show it in context.
- Preserve wording the user has selected or defended. If the assistant's version is smoother but less precise, less natural to the author, or more conclusive, keep or restore the user's wording.
- Give writing notes in terms of reader action: what they will understand, compare, or infer after the change. Do not justify a rewrite with detector scores or “sounds more human” alone.
- Follow the relevant journal, school, or institutional policy on AI-use disclosure. Do not help conceal required disclosure or present generated text as unaided work.

## Personal language and narrative boundaries currently supported

These are the user's recorded boundaries for academic research writing, not a universal style sheet:

- A paragraph should have a reason to exist, pick up something from the preceding paragraph, and move the reader toward the next decision. Repair missing thought or evidence before smoothing transitions.
- State a supported contribution with its full force. Put a limitation where it changes the inference; do not make the paper sound weaker through defensive wording, negative self-labels, or a deliberately downbeat narrative.
- Preserve unusual but intentional wording, productive roughness, and disagreement when they carry the author's judgment. Replace them only when they obstruct the reader's understanding or misstate the evidence.
- Do not import the Zhihu author's punctuation and sentence prohibitions. Do not turn “AI traces” into a detector-evasion target; use reader friction, source fidelity, and meaning preservation as the test.
- Genre-specific choices remain local. For example, the current PtoQ brief allows literary passages and explicitly avoids a symmetrical opening/closing device; that choice must not be applied to an academic paper or another personal essay without a current brief.

The local research-principles library also preserves specific academic-writing preferences from the user's own editing record ([author-style source](</Users/dujiayi/Desktop/BaF3-BFF3-研究考古包/research-methods/research-principles/references/author-style.md>), entries A01–A12 and A16–A17). That record has its own project provenance; resemblance to an outside checklist neither proves its origin nor adopts every item in that checklist. Keep its original scope and force; the source calls these working preferences, not mechanical grammar laws. When editing this user's academic prose, check the relevant ones directly:

- One sentence should carry one result, and a comparison should name its comparator. A referent should have a clear landing point in the preceding sentence.
- Use *significant* for differences, associations, or tests. When an interval crosses zero, the recorded wording is “did not establish an improvement,” not an equivalence claim.
- Keep a concept's name stable across manuscript and code. In the recorded paper, `Endpoint5`, `Uniform5`, and `Nonendpoint5` are single tokens.
- Use a colon for a list, quotation, question, or definition. Do not connect clauses with an em dash.
- Remove an empty “not A but B” lead-in, while keeping negative statements that carry a limitation, null result, or literature gap.
- Vary sentence length and openings. Remove empty paragraph-end summaries, filler transitions, aphorisms, metaphors, and grand claims built around a gerund.
- Prefer plain field language. In the cited manuscript record, *optimal* is reserved for the optimal-experimental-design literature; headings state their content rather than use a rhetorical hook.
- Do not polish a sentence into a stronger conclusion. The author explicitly recorded that over-polishing can raise a conclusion and that saying one less sentence can be preferable.
- When compressing a paper, compare the word saving with the positioning a literature paragraph gives the reader; do not delete it by default.

These preferences do not authorize surface-only editing. Apply a point only when it improves the current passage and does not distort meaning; preserve a meaningful violation when the author chooses it for a specific purpose. Do not transfer these academic choices to another genre without evidence or a current instruction.

When the user asks how language should be organized, read this section with the nearest manuscript case and the current project brief. Do not load it for a routine numerical or syntax fix.

When the task is merely to edit a paragraph, do not load this whole reference unless an AI-like/naturalness concern is raised or the relevant sentence-level issue needs these distinctions.
