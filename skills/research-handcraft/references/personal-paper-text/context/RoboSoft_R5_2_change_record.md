> Private local reading snapshot; captured 2026-12-20.
> Source: `/Users/dujiayi/code/predictive-risk-recording-decisions/06_ROBOSOFT2027/R5.2_改版记录.md`
> Source SHA-256: `c44bddd7dfb038dfbd8f8a5e0b79b0f90a0a6c11f22e288af47033a55550d22b`
> Status: Actual R5.1-to-R5.2 revision and verification record. Historical checks and venue rules were not rerun or refreshed. The contradictory Not restored heading is retained verbatim.
> Reading aid only. Current project records govern edits and scientific facts.

---

# R5.1 to R5.2 change record

Scope: item-by-item record of what the R5.2 revision integrated, restored, deleted and
re-verified, together with the page-limit acceptance. Base for the comparison is the R5.1
manuscript (commit `0ce2e8e`); the result is the current `投稿稿件/main.tex`.

## 1. Why the revision happened

The R5.1 manuscript presented the endpoint, mechanism, fifth-site and structural evidence
together with the soft-arm extension, but the neural-response study that came first — the
12-unit softplus comparison of the nominal and prior-averaged risk criteria — appeared only
as context, and the two stages of the work were not connected in the narrative. Two
constraints shaped the revision:

- **No self-citation.** The neural study and its soft-arm extension are one line of work.
  The paper therefore never describes the neural results as an external or previously
  established study and never cites an earlier manuscript of ours.
- **Restore methods with results.** A restored result must carry the method information
  needed to read it. Restoring numbers alone was explicitly not acceptable.

Every restored item below traces to a frozen protocol or analysis artefact in
`03_REPRODUCIBLE_WORKSPACE/work/evidence/outputs/`; none was taken from the text of an
earlier manuscript.

## 2. Item-by-item diff

| # | Item | R5.1 | R5.2 | Evidence |
|---|------|------|------|----------|
| 1 | Introduction, closing paragraph | One 100-unit stage | Two explicitly ordered stages: 12-unit criterion question, then the 100-unit endpoint question | narrative only |
| 2 | Methods, 12-unit subsection | absent | new `Earlier 12-unit risk-criterion comparison` | `research_v2/holdout_run/protocol.json` |
| 3 | Results, 12-unit subsection | absent | new `Prior averaging did not establish a selection improvement` | `holdout_analysis/summary.json` |
| 4 | Discussion, criterion link | absent | one sentence linking the 12-unit insensitivity to the 100-unit result | — |
| 5 | Discussion, opening | result restatement | thesis sentence then the mechanical explanation | — |
| 6 | Conclusion | endpoint coverage only | endpoint coverage contrasted with the criterion choice | — |
| 7 | Methods, cohort inventory | sharing stated twice | sharing stated once, plus `Reusing a cohort is not a replication.` | — |
| 8 | Methods, wall paragraphs | 255-word and 195-word single paragraphs | split into topic-coherent paragraphs | — |
| 9 | Methods, single-network fit detail | four-clause description of one network's extension | one sentence keeping the matched extension and the evaluation cap | — |
| 10 | Results, duplicate follow-up statement | the 80-network follow-up introduced twice | introduced once | — |
| 11 | Results, comma splice | `... for random selection, The prior-averaged criterion` | `... for random selection. The prior-averaged criterion` | — |
| 12 | `build.py` reference assertion | required each `[N]` at a line start | matches numbers anywhere in the bibliography; count and order still asserted | — |

## 3. Restored content

**Restored, with method information.** The 12-unit softplus comparison of the nominal and
prior-averaged response-risk criteria. The restored material is:

- Model and cohort: 12-unit softplus networks, recurrent form, uncertain gains and biases;
  40 connection matrices with IDs 5000–5039, one truth, one target and nested noise draws
  per matrix, the matrix being the independent unit.
- Design: budgets *M* = 3 and *M* = 6 crossed with all sites or all sites except the
  endpoints; four rules crossing the criterion (nominal, prior-averaged) with the objective
  (one designated response, shared three-response vector); activity and random selection as
  reference rules.
- Inference: within-network averages, 97.5% paired network-cluster bootstrap intervals over
  10,000 replicates, a two-comparison family over the broad prior with endpoints excluded at
  *M* = 3.
- Follow-up: 40 new networks with IDs 6000–6039, primary contrast the prior-averaged
  criterion's forecast of its own realised error.
- Results: −3.74% integrated-response MSE for the single-response objective (97.5% CI,
  −18.48% to +12.12%) and +2.69% for the three-response objective (97.5% CI, −2.95% to
  +11.51%); identical selections in 82/120 single-response designs and 26/40
  three-response designs; raw RMSE 0.008312, 0.008155,
  0.008451, 0.008564, 0.008641 and 0.010606; follow-up score difference −0.46 (95% CI,
  −1.16 to +0.02).

**Re-verified, not re-restored.** Two analyses were checked against their frozen outputs and
left as R5.1 had them:

- The 50000–50039 oracle results. Their cohort is shared with the finite-response
  decomposition, and the manuscript states that sharing, so they are not counted as an
  independent replication. No change was needed.
- The limited-budget endpoint-pair lookahead. Re-evaluation did not establish value beyond
  what endpoint coverage already carries, so it stays out of the paper.

**Not restored.** The 6000–6039 follow-up was re-checked and included, because it tests a
distinct question — whether the prior-averaged criterion forecasts its own realised error.
No further historical experiment met the bar of independent value.

## 4. Deleted content

Deletions were principled, not sentence-level trimming. Each removed material that carried
no information or duplicated material stated elsewhere:

1. The restated cohort-sharing paragraph in Methods, which repeated the sharing facts
   already listed a few lines above.
2. The second introduction of the 80-network fifth-site follow-up in Results.
3. The end-of-paragraph summary sentence in Results that repeated the Discussion.
4. The redundancy in the Discussion between "improved the recurrent-combination estimate
   without lowering error at the designated readouts" and "gains in an internal estimate
   need not lower error at the readouts". Only the first is kept.
5. Implementation minutiae of a single network's fit extension (the number of candidate
   starts and screened candidates), keeping the fact and the cap.
6. The `95%` coverage clause in the restored Results subsection, which the frozen analysis
   reports but which the restored result does not need.
7. The duplicated clause in the inserted Discussion sentence that repeated the following
   sentence about the 100-unit result.

The Introduction's literature paragraphs were deliberately left uncompressed. They carry the
positioning a referee reads for, and shortening them was judged to cost more than it saved.

## 5. Verification

- `build.py` exits 0 with `pdf_pages 7`, `references 27`, `tables 2`, `overfull_boxes false`
  and `source_hashes_verified true`.
- Every restored number was read from the frozen artefacts listed in section 2, not from an
  earlier manuscript. Repeated analyses of a shared cohort are marked as such and are not
  counted as independent validation.
- `validate_robosoft.py` and `validate_handoff.py` both pass.
- No em dashes, no self-citation and no description of the neural study as external work.

## 6. Page-limit acceptance

The live call for papers allows six pages including references, appendices and
acknowledgments, with up to two extra pages available for purchase. The manuscript is seven
pages, so it is one page into the purchasable range: the authors have accepted that one extra
page must be bought, and the call for papers permits the over-length manuscript to be
submitted. What the call for papers does not state is when, how, or for how much the page
is bought; the registration page says fees are still being finalised, and PaperPlaza says
page limits are set by each conference and shows no page-charge step. The one stage the
call for papers does name is the camera-ready version, for restoring masked anonymisation
details, so the purchase is expected after acceptance -- but that is convention, not text,
and the organisers are the only authority on it.
The manuscript fits in seven with no overfull boxes, the reference list and all essential
evidence included. `build.py` asserts the page count stays within the accepted range, so a
later edit that overflows the limit fails the build rather than passing silently.
