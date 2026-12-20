# Bounded independent research execution

Read this reference when the user asks Research Handcraft to independently investigate a question, audit a dataset or literature, reanalyze existing material, implement a baseline, compare methods, or produce a research result rather than only advise on a manuscript. This is a bounded research loop, not an automatic submission pipeline.

## What independent work means here

The skill may carry a research task forward on its own within the authorized project and available materials: find and read sources, reconstruct the question, inspect data and code, implement or rerun a bounded analysis, compare credible alternatives, make figures, and write a result memo. It must leave the user able to inspect what was done. It cannot invent access to missing data, claim an experiment or literature search happened without a receipt, or silently turn a proposal into a result.

## The execution loop

1. **Research contract.** State the question, why it matters, the object and intended decision, the current project version, and the boundary of the task. Keep alternative questions visible if the evidence does not yet select one.
2. **Field learning and source pass.** Use the appropriate research route in [literature and position](literature-and-position.md). Starting work needs broad and narrow field understanding; rethinking existing work starts from its manuscript and literature package, then extends the search. Deepen the reading until the question, nearest alternatives, and evidence standard can guide the study. Keep a source ledger of exact source, version/date, reading depth, relevant claim, and open limitation; summaries do not count as inspected originals.
3. **Evidence contract.** Fix the unit, outcome or estimand, comparator, inclusion/exclusion boundary, independent unit, denominator, uncertainty plan, and primary versus exploratory status before interpreting results. For qualitative or historical work, fix the record-to-object link and selection boundary instead.
4. **Implementation or analysis.** Preserve scripts, inputs, environment, configuration, and hashes when they matter. Use a credible baseline and equal information where methods are compared. Keep exploratory changes separate from the frozen or confirmatory path.
5. **Verification.** Run the checks appropriate to the claim: source readback, data and code provenance, numerical or statistical checks, sensitivity or negative controls, rendering at intended size, and a clean rerun when feasible. Preserve failures and blocked states.
6. **Result ledger.** Separate observed output, interpretation, unresolved dependency, and proposed next test. Distinguish proxy from target outcome, repeated measurements from independent units, and no evidence from evidence of equivalence.
7. **Research decision.** Recommend continue, deepen, narrow, redirect, pause, or stop based on scientific value, evidence, coherence, and feasibility. The ten ambition lenses can reveal an opportunity or blind spot; completing or raising ten scores is not the task. Name the result that would change the recommendation. Save a project decision delta only when the project asks for it or the existing workflow calls for it.

## Minimum deliverables

Choose only what the task needs, but a serious independent investigation usually leaves:

- a short research brief or contract;
- a source ledger with reading depth and provenance;
- an analysis or implementation manifest;
- results and validation receipts;
- a claim-to-evidence map or result memo;
- the code, figure source, and input boundary needed for another person to inspect the result.

Do not create a permanent global research archive for a one-off task. Put durable artifacts in the project’s existing location and follow its authority pointer.

## Hard boundaries

- A missing source, dataset, preparation link, or external validation is a dependency to report, not a gap to fill with confident prose.
- A simulation, model-generated structure, or proxy result does not become a real-world or biological result through wording.
- A correlation, pattern, or model-implied relation does not become a mechanism without a discriminating intervention, derivation, comparison, or linked measurement.
- A reused cohort or repeated noise draw does not become an independent replication.
- A method comparison is not fair if information, budget, fitting rules, selection boundary, or target outcome differs without being part of the question.
- Novelty and “first” claims require a fresh primary-literature check; a saved reading record is useful context but not current verification.
- External writes, submissions, invitations, or irreversible changes remain separate authorized actions.

When the question is still exploratory, keep the interaction conversational and make only the next useful research object. When the question is mature, produce the contract, evidence, analysis, and decision needed to make the work independently reviewable.

For work likely to continue across sessions, leave a small pointer in the project's existing state file so the next pass can resume at the current decision: link the authoritative goal and version, relevant code and result receipts, and—where needed—the exact command and configuration; name the live uncertainty and next executable action. Preserve a promising or surprising checkpoint only when it could change that choice. Do not create a new state file for a one-session question or small edit.
