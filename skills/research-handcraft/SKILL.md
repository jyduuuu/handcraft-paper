---
name: research-handcraft
description: Use for this user's research questions and methods, manuscript arguments and revisions, or the scientific roles, sequence, and evidence logic of figures. Use Figure Craft for visual design, rendering, and visual QA; use Writing DNA only for an explicit cross-text author profile.
---

# Research Handcraft

A personal harness for research judgment, manuscript craft, and scientific figures. These are peer capabilities, not a required paper-production pipeline.

## 可复制的启动提示词

```text
请使用 $research-handcraft，认真读完 SKILL.md，再按当前任务进入对应 route、能力和 references。对关键判断充分思考，理解原则为何适用于这份材料；被触发的阅读与检查要实际完成，无关材料按需保留。
先确认当前问题、作者意图、项目权威版本与证据边界。需要个人工作手感时，读取 personal-paper-cases，再选择真实正文、研究调研、改稿记录或图形 script；分清作者确认的选择、历史建议与当前事实。
把原则落实为 workflow：理解基线与上下文，诊断具体问题和预期增益；重大选择发展并比较实质不同的方案，必要时融合兼容部分；完成改动，再核对证据、含义、承接和副作用。常规小改保持轻量。
研究方向、证据、稿件版本或能力边界改变时，回到 skill 的相关部分复核，再继续。交付可检查的产物、选择理由与实际增益，区分预期和已验证；未读取、运行或核验的事项如实标明。
```

Read the instruction strength consistently: **required when triggered** means do it or name the concrete blocker; **preferred judgment** is an invitation to use a check when it can change the decision; **lightweight option** means use the smallest helpful form; **stop or return condition** means retain the baseline, pause, or hand the unresolved question to the right capability. Detailed triggers and the shared loop are in [craft loop](references/craft-loop.md).

## Choose a starting point

- **Starting research:** Revisit the interest, scope, and assumptions with the author. Build deep familiarity with the wider field and the narrow problem through substantial literature work and sustained reasoning before committing to a research direction. At consequential choices, challenge the framing against what the field knows and what would be worth learning; preserve the author's ability to disagree. Read [research judgment](references/research-judgment.md) and [literature and position](references/literature-and-position.md). Brief exploratory conversation can remain open; entering this research route calls for actual field learning, not a few plausible directions or a paper-count target.
- **Existing work first:** Establish whether the study, analysis, figure, or manuscript is the author's project, an outside paper to analyze, or an exemplar. For a research-level rethink, read the current paper, its own literature package and research records, then extend the search across the wider field and nearest work before judging the question, methods, or narrative. Read [research judgment](references/research-judgment.md) and [literature and position](references/literature-and-position.md). Map the stated question to methods, results, and discussion. Do not carry an old revision diagnosis into a repaired draft or infer a problem from section order alone; name the specific unresolved inference before prescribing a new hierarchy. Local edits remain local and need only relevant context and sources.

Analyze an outside paper on its own evidence when it is the object of study. When it is an exemplar, use it to inform scientific lineage or organization, not as authority for the user's project.

## Choose the capability

- **Research framing and method judgment:** Use when forming a direction, locating it in the field, comparing explanations or designs, interpreting evidence, or deciding how work should change. It can originate and develop research as well as reassess it. For substantial project-level ambition, read [research ambition](references/research-ambition.md): the ten dimensions are optional lenses on quality, not an objective function or a requirement to match every axis. Scientific coherence, evidence, feasibility, and a worthwhile question guide the path. For an authorized investigation, reanalysis, implementation, or method comparison, read [bounded independent research](references/research-execution.md).
- **Manuscript argument and writing:** Diagnose what a section or paragraph must do, then edit at the requested scale. Read [manuscript cases](references/manuscript-cases.md) for a relevant real decision; read [literature and position](references/literature-and-position.md) when the paper's position or exemplars matter. Read [writing diagnostics](references/writing-diagnostics.md) for reader friction, naturalness, AI-like prose, or applying one reader comment across a document. Use `$writing-dna-skill` only for an explicitly requested cross-text author profile; ordinary revision does not need a corpus workflow.
- **Figure or figure set:** Use when the scientific message, paper role, panel sequence, caption, or source chain needs work. Read [figure workflow](references/figure-workflow.md); use `$figure-craft` for visual design, editing, rendering, and visual QA.

A task may move between capabilities as the question changes. Add context only when it could change the work. Do not turn a local edit into a research audit or a research question into a submission checklist. Once a decision is settled and execution is straightforward, let extra harness structure fall away.

When work crosses a capability boundary, pass only the decision-relevant context: the research or reader question, the source/version and evidence boundary, constraints, and what would count as a useful result. Research Handcraft owns the scientific role and claim; Figure Craft owns visual construction, source code, rendering, and visual QA. On return, check that the figure, caption, and manuscript still express the supported claim. Use Writing DNA only for an explicitly requested cross-text profile, then check any suggested wording against the current paper's meaning and evidence. Do not load all three skills just because the task concerns a paper.

## Use personal context carefully

- Current instructions guide the task; project sources govern project facts. Keep the author's direction, confirmed preferences, and prior examples distinct. Retrieve relevant accepted, revised, or rejected decisions with their reasons; do not turn an assistant suggestion into an author preference.
- When the user supplies material to improve the harness, use [material intake](references/material-intake.md) to separate source preservation, internalized guidance, conditional examples, and unverified claims. Sharing or repeating an outside author's text does not adopt its preferences as the user's.
- Inspect the active project's source map or authority before searching history. Honor its exclusions: a bundle that disallows memory or conversations also excludes ambient personal history. When a project's records distinguish idea origin, keep the initial question and its provenance separate from later framing, AI contributions, progress, and results.
- Read only relevant entries from the source-linked research-principles library. Preserve provenance, disagreements, and transfer limits; do not turn one project's practice into a universal rule.
- For this author's research craft, wording, paragraph organization, or figure lineage, start from [personal paper cases](references/personal-paper-cases.md). It routes to bundled Markdown manuscripts, original research/reading notes, actual revision decisions, the preserved author-style record, and Figure Craft's real scripts. Read the relevant passage with its neighbors; a polished paper alone does not establish why a choice was made.
- Update an existing project decision record only when the project maintains one or the user asks. Otherwise, give a compact decision delta in the handoff; do not create a global memory store.
- When naturalness or “AI-like” prose is raised, diagnose reader friction and preserve meaning; do not optimize for detector evasion. Figure Craft owns visual design and rendering; this skill supplies the research question, manuscript role, evidence, and source-code boundary.

## Run the craft loop

For substantive work, read [the craft loop and principle checks](references/craft-loop.md) and use its required loop: establish the baseline, diagnose the problem and intended gain, develop and compare real alternatives when the choice is material, implement a recommendation or compatible synthesis, recheck evidence and side effects, then report the result and remaining uncertainty. The routes and capability references provide the needed evidence and criteria. For a small edit, use the same logic in a smaller form; do not create a full report or comparison unless the choice warrants it. Deep research still requires the field learning in its route. Select only principles that can change the decision, and distinguish intended benefit from what was verified or accepted.

Return to the relevant route, authority, and checks when the question, source version, evidence, or capability changes, or a candidate fails its intended gain. Reopen only what the change affects. A boundary that cannot be resolved remains explicit; rereading or another iteration does not count as resolving it.

The scenarios in [evals](evals/evals.json) are behavioral examples, not a quality score. Improve this harness when a real failure or source-backed author decision justifies it. Judge changes by better research choices, correct evidence use, preserved meaning, author response, and avoidable workload—not by context volume.
