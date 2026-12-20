# Manuscript cases: actual choices and their reasons

Read only the case closest to the current task. These examples preserve actual project decisions; they are not universal templates. Follow the current project's authority file when selecting a working version.

For bundled full-text Markdown, original research and writing notes, and the preserved author-style record, use the [personal-paper material map](personal-paper-cases.md). This page focuses on actual revision choices; that map explains the research lineage and connects each choice to its wider prose context.

## ICBR: keep a chosen argument, make only supported improvements

Primary example: [`ICBR2026_Abstract_v5.md`](</Users/dujiayi/code/predictive-risk-recording-decisions/03_REPRODUCIBLE_WORKSPACE/work/evidence/ICBR2026_v4_pack/04_submission/ICBR2026_Abstract_v5.md>). Prepared locally on 18 October 2026; not submitted. The v5 record keeps the author-selected v3 title and four-paragraph abstract while making three supported edits.

The four paragraphs move from the problem, to design and unit of analysis, to primary results and the distinct forecast test, then to an exploratory 100-unit extension. That order helps the reader distinguish primary evidence from extension. The change record explicitly rejects moving agreement counts ahead of the primary effect because it would disrupt the chosen sequence without enough benefit.

Useful actual edits:

- `nested within networks` becomes a concrete account of the repeated parameter/noise/readout draws and names networks as the analysis unit. The reason is audience clarity without changing the statistical meaning.
- The result adds that one network supplies about 64% of the summed forecast difference and states the aggregate direction. This prevents a favorable-looking score from being over-read.
- The exploratory extension replaces uninformative `varied` with checked counts of intervals in both directions while retaining its exploratory status.

Rejected choices matter too: an unsupported “few channels” opening, a generic practical conclusion, a full rewrite, optional headings, a longer extension result, and word substitutions that add no clarity. Use this case when deciding whether to preserve an author-approved draft and make a bounded revision. Do not generalize its four paragraphs or exact result order to other abstracts.

## RoboSoft: connect distinct study stages through the shared question

Primary examples: [`R5.2 change record`](</Users/dujiayi/code/predictive-risk-recording-decisions/06_ROBOSOFT2027/R5.2_改版记录.md>) and the [`current R5.2 manuscript source`](</Users/dujiayi/code/predictive-risk-recording-decisions/06_ROBOSOFT2027/投稿稿件/main.tex>). The record identifies R5.1 (`0ce2e8e`) as the comparison baseline and R5.2 `main.tex` as the revised result.

R5.1 foregrounded the 100-unit soft-arm stage; the earlier 12-unit neural risk-criterion comparison remained background, leaving the stages narratively disconnected. R5.2 orders them in the Introduction, restores the first stage in both Methods and Results, and connects the question to the later endpoint result in Discussion. This is a question-led bridge between distinct stages, not a chronological lab diary.

In a later explicit rethink, inspect the current prose before carrying that old diagnosis forward. The R5.2 Introduction already states the shared question—endpoint allocation versus risk-based selection and whether the effect carries through a neural-to-mechanical interface—then names the two stages; the Results follow those stages and the Discussion opens with the endpoint thesis. There are concrete, local issues to check: the closing Introduction sentence says “a five-site recording budget in two stages,” but the restored 12-unit stage uses budgets *M* = 3 and *M* = 6; it then says “Holding that criterion fixed,” although the 100-unit work compares both nominal and prior-averaged criteria. The paper's categorical statement that criterion choice “does not” affect results also exceeds what uncertain criterion contrasts establish. These support precise scope and inference edits. They do not by themselves show that the stages need a new hierarchy; a more compelling endpoint-centered story is not evidence that the existing one misleads readers. Prefer the smallest supported correction and reserve broader reprioritization for author judgment or demonstrated reader/inference friction.

The record makes the trade-offs concrete: restored results bring the method needed to interpret them; reusing a cohort is labeled as reuse, not replication; endpoint-pair lookahead stays out because review did not establish added value; long Methods paragraphs are split by topic; repeated cohort facts and duplicate result introductions are removed; literature-positioning paragraphs stay because compression would cost reviewer context. The seven-page build sits within the call's stated purchasable extra-page range, and the build enforces the accepted limit.

An earlier, separate Git diff is preserved at `/Users/dujiayi/Documents/Codex/2026-12-16/skill-skill-harness/work/robosoft_actual_language_diff.patch`. It shows sentence-level edits that keep the paragraph otherwise intact. Its local notes explicitly caution that keyword or sentence-pattern counts are diagnostic clues, not global thresholds.

Use this case when a manuscript has multiple analyses or stages and readers need to understand why they belong in one argument. Restore or connect content only when the source evidence and reader task support it.

## Ba/F3: preserve complementary evidence and distinguish project authority from a later copy

The Ba/F3 workspace deliberately contains multiple manuscript and figure states. Before editing, read its [`06_manuscript/README.md`](</Users/dujiayi/Desktop/BaF3-BFF3-研究考古包/06_manuscript/README.md>) and linked [`CURRENT_AUTHORITY.md`](</Users/dujiayi/Desktop/BaF3-BFF3-研究考古包/00_project/editorial_convergence_2026-11-28/CURRENT_AUTHORITY.md>) plus [`ACTIVE_GOAL_V8.md`](</Users/dujiayi/Desktop/BaF3-BFF3-研究考古包/00_project/editorial_convergence_2026-11-28/ACTIVE_GOAL_V8.md>). The recorded root authority (28 November 2026) says D2.3 is a locked comparison baseline/evidence reservoir, not an active writing base; D2.8 was still under whole-paper review and unadopted. Do not infer authority from a later timestamp or “clean copy” folder name.

The [`2026-12-02 clean-copy manuscript`](</Users/dujiayi/Desktop/BaF3-BFF3-研究考古包/06_manuscript/submission_copy_2026-12-02_v1/Cell_identity_provenance_and_experimental_state_in_BaF3_research.md>) is still a valuable polished example of paragraph and evidence organization: it moves from Ba/F3 experimental state to identity/source-record questions; separates expression, acute IL-3, and documentary analyses in Methods; presents biological expression findings before publication-record findings; and says these streams are complementary but independent because no sample/preparation link connects them. Its receipt says submission assembly remains open and Figure 3 production typography checks are unresolved. Treat it as a clean-copy branch and writing/figure example, not as evidence that it superseded the manuscript authority or became a submitted paper.

A separate 1 December 2026 receipt records Figure 3 ABC v17—A/B candidate 43 plus C17—bound and independently checked in a 17-page V16.3 author reading copy, with the figure displayed across pages 16–17 at native width. The A/B source manifest was an earlier status snapshot; the final reading-copy receipt records a later, scope-specific selection. This did not establish single-page journal compliance or supersede the 2 December clean-copy branch or the root manuscript authority. Keep each artifact's adoption and readiness state attached to its own receipt.

For any later status question, read beyond these two manuscript records. The 8 December B65 architecture reference package explicitly says the 7 December v4 remains the formal paper and that its candidate versions did not modify it. That package is a later research/writing reference, not a manuscript adoption record. If the latest project authority and this dated status statement do not identify the same working base, report the conflict and dates instead of selecting the newest-looking file.

Transferable reasoning: keep statement-level reporting distinct from completed testing; transcript ranks distinct from pathway activity; and thematic proximity distinct from a direct biological or material link. The paragraph should make those boundaries understandable at the point where the reader might otherwise combine the evidence.

## Applying a case

For any candidate choice, identify:

1. What the existing version did.
2. What the author or editor changed, kept, or rejected.
3. The recorded reason and its evidence source.
4. The reader problem that reason addresses.
5. The scope and status boundary that prevents over-transfer.

If any of these are missing, mark your interpretation as a hypothesis and do not store it as an established personal rule.
