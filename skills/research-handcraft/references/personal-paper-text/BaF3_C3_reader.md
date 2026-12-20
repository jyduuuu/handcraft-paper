> Private local reading snapshot; captured 2026-12-20.
> Source: `/Users/dujiayi/Desktop/BaF3-BFF3-研究考古包/coordination/manuscript_final_package_2026-12-07_C3/documents/Main_manuscript.md`
> Source SHA-256: `dc18cc021806862c52f9e63c8ec2facabc3fd4fbc2186ae53928d068b2098586`
> Status: C3 local revision package, 2026-12-07. A manuscript-reading case, not whole-study reanalysis, final author adoption, or submission. Read context/BaF3_C3_package_status.md for scope.
> Reading aid only. Current project records govern edits and scientific facts.

---

# Cell identity, provenance and experimental state in Ba/F3 research

## Abstract
Ba/F3 supports studies of oncogenic signalling and cytokine dependence, yet its name alone does not specify the material or experimental state. We examined identifiers, acquisition stages and testing statements in a purposive 65-record register using version-linked source comparisons and material-attribution rules. A separate literature map covered over 13,000 identifier-linked retrieval objects. For the transcriptomic analyses, we compared engineered states across three datasets using within-study percentile-based component scores and analysed a separate acute interleukin-3 (IL-3) dataset using differential-expression and competitive gene-set tests. Eight records cited ATCC HB-283 for Ba/F3, although this accession identifies the distinct BF-F3 hybridoma. Source-context comparisons distinguished acquisition stages, engineered-clone labels and the material scope of reported tests. Expanded source windows recovered additional testing-related statements, while some material assignments remained unresolved. Five of seven engineered-state comparisons retained higher feedback-component scores than study-specific reference values across scoring checks. Acute IL-3 restimulation induced *Cish* and *Socs3* across model specifications. Both genes also ranked higher in TEL-FGFR1 cells than in parental cells. Construct and cytokine conditions covaried in documented engineered-state contrasts. Competitive gene-set findings were specification-sensitive. This case study documents identifier miscitation and material-attribution problems in Ba/F3 reports and shows why construct, cytokine exposure and reference group must accompany interpretation of expression differences.

**Keywords:** Ba/F3, cell-line reporting, provenance, experimental state, transcriptomics, document analysis

Main text (including headings): 3,732 words; Figures: 4; Tables: 0.

## Introduction

Ba/F3 cells are used to test whether an introduced protein can sustain growth after interleukin-3 (IL-3) withdrawal. P210bcr/abl transformation established this use of growth-factor independence (Daley and Baltimore, 1988), and Ba/F3 now supports engineered-receptor assays and studies of cytokine-regulated transcription (Freed et al., 2017; Nanou et al., 2017). Its pro-B-cell origin distinguishes Ba/F3 from BF-F3, an anti-myosin antibody-producing hybridoma associated with ATCC HB-283 (ATCC, 2026; Bairoch, 2018). Within Ba/F3, parental stocks and engineered descendants introduce further distinctions. The reader therefore needs to connect the reported designation to the preparation used and the construct and culture conditions compared.

Provenance records, identifiers and authentication assays contribute different evidence about a cell model (Freshney, 2002). Mouse STR profiling has undergone inter-laboratory validation (Almeida et al., 2019). SNP-array analysis found that the Ba/F3 material tested by Didion et al. matched C3H/HeJ more closely than the reported BALB/c background (Didion et al., 2014). Cellosaurus connects names, provider accessions and recorded parent relationships (Bairoch, 2018). Culture selection and genetic modification can further change descendants and their responses (Ben-David et al., 2018; Zaaijer et al., 2021). Interpreting an identity result therefore requires both the tested material and its reference.

Studies of cell-line reporting have related RRID use to problematic-cell-line records and examined non-verifiable names through article and catalogue comparisons (Babic et al., 2019; Oste et al., 2024). Published name–accession discrepancies include Ba/F3 reports citing HB-283, which identifies BF-F3 (Tai, 2024). A further question concerns which material a source or testing statement actually describes. Upstream origin and immediate receipt can concern different acquisition stages, while a reported procedure may cover another cell line, an entire panel or an engineered derivative. Comparison of source wording, material roles and publication versions distinguishes name–identifier conflicts from differences in acquisition stage and testing subject.

We conducted a Ba/F3-focused case study examining how publication records link source and testing statements to materials, and how expression differs across engineered states and IL-3 conditions. Literature mapping drew on an archive of over 13,000 identifier-linked retrieval objects; source analysis used a separately assembled, purposive 65-record register. Version-linked comparisons distinguished identifier conflicts, reported source roles, testing scope and engineered derivatives. Targeted source expansion assessed whether recovering more statements also clarified their material attribution. Complementary transcriptomic comparisons examined how construct, IL-3 exposure and reference group shape the interpretation of Ba/F3 expression measurements.

## Materials and methods

### Study design and documentary discovery

This case study combined structured document analysis of Ba/F3 research with complementary reanalysis of deposited transcriptomes. Documentary work included database-scale literature mapping and version-linked analysis of identifiers, acquisition, derivation and testing in a purposive 65-record register (B65). Retrieval objects, publication records and source-bound assertions were separate units. Expression comparisons used deposited samples or libraries within specified contrasts.

Broad Europe PMC and OpenAlex searches used Ba/F3, BaF3 and Ba-F3 variants without requiring supplier or conflicting-identifier terms. Persistent-identifier linkage joined 16,690 channel-qualified source memberships into 13,147 retrieval objects. Word unigram/bigram TF-IDF, SVD and UMAP represented the 12,883 objects with usable nonzero title features; 264 remained without coordinates. B65 labels were not used to fit the map (Manning et al., 2008; McInnes et al., 2018). This map describes the retrieved literature's lexical structure (Figure 1A).

Targeted searches used spelling variants, BF-F3 identifiers including HB-283 and CVCL_1963, and subsequently ATCC supplier terms. Targeted discovery also used PMC full text, PubMed citation lookup, exact-phrase web searches, citation links and supplier-reference resources. Database queries and rule-based matching generated candidates, followed by model-assisted screening and human verification. The archived nested sets from these searches contained 1,103 retrieval objects, 830 with PMCID-named cached material, 793 with text co-occurrences and 94 with sentence candidates and historical decisions. B65 partly overlaps these search sets. The broad map, targeted retrieval and purposive register provide complementary discovery and analysis sets (Supplementary Figure S6).

Source collection included publisher articles and supplements, author manuscripts, supplied PDFs, dated catalogues and a dissertation. Cross-source comparisons used persistent identifiers and source versions to reconcile duplicate retrievals. B65 retained distinct PMIDs; complete work-level deduplication was not established. Two later targeted follow-ups used rendered publisher PDFs and their Reporting Summaries. Each article and its summary formed one paper-level case. They were tabulated separately without changing B65 membership (Supplementary Table S9). Supplementary Table S16 summarizes the discovery and analysis sets.

### Local source coding and contextual attribution

Structured document analysis examined provenance and quality-control statements (Bowen, 2009). Language models assisted candidate-passage extraction and structured annotation, alongside human coding and source-context verification (Grimmer and Stewart, 2013). We constructed a version-linked assertion ledger that connected source locators and passages or labelled paraphrases to judgments about material, acquisition or derivation stage, procedure, outcome and claim scope (Moreau and Missier, 2013). Scripts supported passage location, linkage and tabulation. A separate post hoc comparison used two annotation runs from the same model family on identical supplied source windows and retained their unadjudicated outputs (Supplementary Table S13).

W0 comprises each record's initially selected and archived source passages; it does not imply complete article-level coverage. Coding distinguished a reported procedure, its result, a status without a procedure, an explicit report that testing was not performed, and no claim located. The label “not assessed” recorded source coverage. Contextual distinctions developed through close reading were applied where supported by the inspected text. Each record received one reporting disposition and was summarized across eight topics and source-statement types. The identity-related reporting topic included authentication, profiling, certification and explicit reports that authentication was not performed. Statements about construct-level authentication could receive both identity-related and construct-validation labels; morphology and functional dependence were separate topics. Five-field configurations linked purpose, named object, material layer, execution and result. Each configuration retained fields from a single statement. Profiles describe reporting patterns (Figure 1B; Supplementary Table S1).

### Targeted source-window comparison

Seventeen records were purposively selected for source expansion or to represent distinct claim types, based on prior inspection of source passages and preliminary judgments about topic and material scope. For each record, we compared all retained W0 passages with W0 plus verified targeted additions. Each retained source window was linked to its coded assertions and recorded disposition.

Eight topics were evaluated under three material-attribution rules. Topic assignment (definite, candidate or outside-topic) was coded separately from material attribution. The any-material rule admitted relevant statements about any material. The Ba/F3-inclusive rule admitted direct Ba/F3 subjects, unambiguous antecedents or qualifying groups including Ba/F3; the Ba/F3-explicit rule admitted only the first two. Listing Ba/F3 within an enumerated group did not itself satisfy the explicit rule. A definite, admitted assertion yielded 1, including an explicit report that a procedure was not performed. An eligible topic candidate, or unresolved material attribution under a Ba/F3-constrained rule, yielded ?. Other assertions yielded 0, including topic-relevant statements excluded by the material-attribution rule. Each record–topic–rule cell retained 1 if present, otherwise ? if present, and 0 otherwise. Procedure and result were retained separately and did not determine these reporting states. Clear group coverage and linkage to a particular preparation remained distinct judgments. Excluding the other-material and publication-version cases yielded a 15-record sensitivity analysis. The paired states reuse the same records and do not estimate population detection rates (Steegen et al., 2016). Mycoplasma paired states for all 17 records are shown in Supplementary Table S1D; complete eight-topic paired states and source locators are retained in the Supplementary Data (W17); Supplementary Figure S5 shows the 15-record sensitivity.

A separate historical pilot retained 15 fixed excerpts. Figure 2 displays nine of twelve review targets selected after inspection. The pilot coded claim status, material scope and method/purpose/result fields within each excerpt. Its windows and definitions were separate from B65 W0 and the paired-window analysis; detailed rules, query and mapping settings, and source-window dispositions are in Supplementary Methods.

### Within-study expression comparisons across engineered Ba/F3 states

We analysed 33 deposited sample labels using GSE111292 FPKM, GSE185860 count and GSE272597 TPM matrices (Jin et al., 2019; Brown et al., 2022; Lv et al., 2025; NCBI GEO, 2020, 2021, 2024). Matrix scales, sample-to-column mappings and contrast definitions were checked against archived source records. Investigator-selected markers defined B-cell receptor (BCR), IL-3 receptor/transducer and response/feedback groups. Within-sample gene percentiles were averaged and centred on each study's reference-group mean. Seven engineered-state comparisons yielded 21 descriptive component summaries. Mean/median aggregation, shared and study-specific gene universes and within-component gene omission assessed scoring sensitivity. Marker coverage, reference groups, score formulas, stability criteria, annotation-only GSE145190 and culture context are in Supplementary Methods and Table S8.

### Acute IL-3 response and competitive gene-set tests

GSE79519 contained ten wild-type-labelled Ba/F3 libraries: five after 6 h IL-3 deprivation and five after deprivation followed by 30 min restimulation with 10 ng/mL IL-3 (Figure 4A; Nanou et al., 2017; NCBI GEO, 2016). The primary DESeq2 model estimated restimulated-minus-deprived expression with deposited sequencing platform as a covariate; HiSeq-only and all-library sensitivities omitted that covariate (Love et al., 2014). GEO/ENA annotated four HiSeq 2000 and one NextSeq 500 library per condition, differing from the article's all-HiSeq statement; culture dates and preparation independence were not established. BH adjustment used each model's complete finite-P-value family (Benjamini and Hochberg, 1995).

CAMERA compared eligible mouse Hallmark sets with genes outside each set in the model-specific test universe (Wu and Smyth, 2012; Liberzon et al., 2015; Castanza et al., 2023). Filtering, unshrunk estimates, Wald intervals, set eligibility, transformations, designs and correlation estimation are specified in Supplementary Methods. Tables S2–S7 retain complete results, metadata and a count-level reconstruction, which checked archived inputs and computations without FASTQ remapping or new biological preparations.

## Results

### Documentary findings in Ba/F3 publication records

Strict identifier linkage connected 63 of the 65 B65 records to the broad retrieval archive; one match was cautionary and one record was unmatched (Figure 1A). Contextual reading distinguished identifier conflicts, reported origin and receipt, testing scope and locally engineered derivatives (Figures 1 and 2).

#### Identifier conflicts and reported source roles required different clarification

B65 contained eight identifier-conflict records, 52 supplier-statement records, three semantic-ambiguity records involving unresolved material allocation, and two exclusions for other-material scope and journal-version attribution (Figure 1B). Within the supplier-statement category, no conflicting identifier was located in the inspected passages.

All eight identifier-conflict records paired the Ba/F3 name with ATCC HB-283, the accession assigned to the distinct BF-F3 hybridoma (ATCC, 2026). In Iyer et al.'s supplementary methods, Ba/F3 was paired with both HB-283 and RRID:CVCL_1963 (Iyer et al., 2022). In the retained corrected proof of Freed et al. (2017), the Ba/F3–HB-283 pairing appeared in both the resource table and culture paragraph. The two separate follow-ups likewise placed HB-283 in descriptions of an engineered derivative's parent or an upstream ATCC origin alongside laboratory receipt (Sakuragi et al., 2021; Casirati et al., 2023; Supplementary Table S9).

The source wording distinguished upstream origin, immediate receipt and providers of engineered derivatives. In Cheng et al.'s (2016) Ba/F3-derived reporter screen, the Cell culture passage jointly described Ba/F3, HDMYZ and 293T as originating from ATCC and being received from Todd Golub's laboratory (Figure 2). The origin and receipt statements can coexist; a transfer record would connect those source stages to the reporter preparation. Sanda et al. (2013) distinguished ATCC-obtained Ba/F3 from TEL-JAK1/2/3- and TEL-ABL-expressing derivatives obtained from Richard Moriggl. The DNA-fingerprinting statement in the same culture section concerned T-ALL cells (Supplementary Table S14). These source and testing statements refer to different materials. Melgar et al. (2019) reported both provision by M. Azam and purchase from ATCC without assigning them to a particular stock or experimental stage (Supplementary Table S1, accompanying source audit).

Unser's dissertation documented an engineered derivation from parental Ba/F3 supplied by Jacqueline Marvel. STAT5A-wt-FLAG and constitutively active STAT5A-1*6-FLAG constructs were introduced separately, followed by G418 selection and two rounds of limiting dilution. Selected clones A7 and F7 were subsequently abbreviated Ba/F3-wt and Ba/F3-1*6 (Unser, 2018). In that local usage, wt identifies the STAT5A transgene variant in clone A7. The derivation distinguishes this engineered clone from its parental comparator (Supplementary Table S15).

Publication version changed attribution in the Geeraerts case. The June 2020 preprint named DSMZ for Ba/F3 culture and ATCC for RPL10 engineering. The retained author manuscript specified DSMZ ACC-300 and RRID:CVCL_0161 and reported MycoAlert testing of all cell lines before use; its linked engineering supplement omitted the ATCC parenthesis (Geeraerts et al., 2020, 2021). The record remained excluded from journal-associated ATCC attribution. The testing statement was already in W0, and stock continuity across the culture and engineering passages remained unresolved (Supplementary Table S15).

#### Testing statements differed in subject and reported event

Identity-related quality-control wording occurred in 11 records under any-material attribution, eight under Ba/F3-inclusive attribution and two under Ba/F3-explicit attribution. The three any-material records outside inclusive attribution concerned human-cell STR analysis, MCF7 authenticity and T-ALL fingerprinting (Wang et al., 2022; Geeraerts et al., 2021; Sanda et al., 2013). In Wang et al., confirmation of exogenous EGFR expression in engineered Ba/F3 concerned a separate object from the human-cell STR statement (Supplementary Table S14).

The eight Ba/F3-inclusive records covered several reported events. One described group-level STR authentication, one provider-scoped STR identification and one supplier authentication of a group including “BaF3/ITD”. Four reported no reauthentication or further authentication; one of these also used a “certified” descriptor. The remaining record described Sanger sequencing in engineered FLT3 models. The two Ba/F3-explicit records were the sequencing statement and an explicit statement that reauthentication was not performed (Supplementary Table S14). The source-linked assertion ledger retains these distinctions; the collapsed reporting states do not.

Melgar et al. (2019) reported STR-locus analysis at receipt and after experimentation for all cell lines, including Ba/F3, and a group-level negative Mycoplasma statement. This wording supports coverage of the reported cell-line panel. A Ba/F3-specific profile, comparator and link to the assayed preparation would support a preparation-specific interpretation. These details were not located in the inspected paragraph. The publisher-final article and linked supplements remained unassessed (Supplementary Table S15). Functional testing addresses a separate question. Cheng et al. (2016) reported testing whether growth required IL-3; IL-3-supplemented culture alone specifies a growth condition.

Ten W0 records contained a Mycoplasma-related statement: two reported a procedure with a negative or “free” result, five a procedure without a stated result, two a negative or “free” status without an explicit procedure, and one explicitly stated that testing was not performed. The last record was Ba/F3-explicit under the register rule. After scope/version exclusions, nine records remained in a 2/4/2/1 distribution. These patterns show why a topic label cannot identify a procedure, its subject and its outcome.

#### More source text increased coverage without resolving every attribution

Among the 17 selected records, expanded context increased the number with captured Mycoplasma-related statements from 6 to 14 for any material and from 6 to 11 under Ba/F3-inclusive attribution (Supplementary Table S1D; Supplementary Data, W17). The five additional Ba/F3-inclusive records reported testing procedures without stated outcomes in three cases, a negative result in one, and a statement that testing was not performed in one. The additions therefore changed both coverage and the mix of reported events. No record met the Ba/F3-explicit rule in either source window. In the expanded window, the same three records had unresolved material attribution under both Ba/F3 rules.

An added passage in Kampa-Schittenhelm et al. (2013) reported PCR testing and Mycoplasma negativity, but its material attribution remained unresolved. It increased any-material statement capture without establishing Ba/F3 coverage. The Ba/F3-explicit nonperformance record in B65 W0 was outside the 17-record subset. The number of records stating that IL-3 dependence had been tested increased from zero to one under each rule, without a reported outcome.

In the 15-record sensitivity analysis, expanded source windows still captured additional Mycoplasma-related statements and the single report of IL-3-dependence testing. The increase in Ba/F3-explicit genotype/target reporting in the 17-record analysis depended on one excluded scope/version-annotated record (Supplementary Figure S5).

### Experimental state and reference group in deposited transcriptomes

#### Feedback-component ranks varied across engineered states

Within GSE111292, TEL-FGFR1 showed the largest mean feedback-component rank shift, +27.04 percentile points relative to parental cells (Figure 3B). Parental cells provided references for EGFR-L858R-T790M, TEL-FGFR1, TPR-MET and CCDC6-RET; TPR-FGFR1 used empty vector, and BCR-ABL1/SFPQ-ABL1 used MSCV. Higher *Cish*, *Pim2*, *Socs1* and *Socs3* ranks accompanied the TEL-FGFR1 shift (Figure 3A). The scores summarize expression ranks within each study.

Five feedback-component comparisons remained positive across mean/median scoring, shared and study-specific gene universes and every single-gene omission. They involved EGFR-L858R-T790M, TEL-FGFR1, TPR-MET, BCR-ABL1 and SFPQ-ABL1. The CCDC6-RET and TPR-FGFR1 mean shifts were −1.59 and +0.84 percentile points, and their directions were sensitive to gene choice. BCR-ABL1 and SFPQ-ABL1 also had lower scores for the B-cell receptor and IL-3 receptor/transducer components than MSCV across the scoring checks (Table S8).

Fifteen of 21 component summaries retained direction across all scoring checks; all 21 retained the same direction under shared- and study-specific-universe ranking, although their magnitudes changed. Under single-gene omission, the TEL-FGFR1 feedback shift remained positive (+23.16 to +32.42 percentile points), whereas the CCDC6-RET range spanned zero (−2.90 to +0.18). All three TPR-FGFR1 components were direction-sensitive. These ranges describe sensitivity to gene choice (Figure 3B; Supplementary Figure S1; Table S8).

Experimental conditions also differed between the compared groups. GSE111292 reports IL-3-supplemented parental cultures and IL-3-free Ba/F3-RTK cultures as the default, without an exception in the inspected RNA-seq supplementary legend. GSE185860 supplied IL-3 to MSCV controls but not fusion groups (Jin et al., 2019; Brown et al., 2022; NCBI GEO, 2021). These contrasts combine construct and culture condition, so stable expression differences do not isolate the contribution of the construct.

#### Acute IL-3 induction coexisted with model-sensitive gene-set findings

The platform-adjusted GSE79519 model identified 2,038 differentially expressed genes among 10,862 genes with finite P values (BH-adjusted P < 0.05). Among the ten selected genes in Figure 4B, *Cish* and *Socs3* had log2 fold changes of +4.838 and +5.942, respectively (Supplementary Figure S2; Table S3). Six of the ten selected genes passed full-family correction; *Il3ra*, *Stat5a*, *Stat5b* and *Cnr2* did not.

All 2,038 primary hits retained estimated direction in the HiSeq-only fit; 1,289 passed BH correction in both models. *Fos* had no finite HiSeq-only P value, separating estimated direction from testability (Supplementary Figure S4).

No Hallmark set passed BH correction among 40 eligible sets in either the platform-adjusted or HiSeq-only model (0/40 each); minimum primary FDR was 0.0584. IL2–STAT5 signalling and TNFα signalling via NF-κB had upward directions in all three fits but passed BH correction only in the unadjusted all-library fit (Figure 4C; Supplementary Figure S3; Table S4). The models reuse one cohort. Gene induction can coexist with nonsignificant competitive enrichment because CAMERA compares a set with genes outside it; nonsignificance does not establish pathway inactivity.

## Discussion

This Ba/F3 case study identified distinct problems in interpreting cell-line records and expression comparisons. Version-linked source analysis distinguished identifier conflicts, reported origin and receipt, panel-level procedures and engineered-clone labels. Expanded context recovered additional testing-related statements, including reports that testing was not performed, while some material assignments remained unresolved. Within-study transcriptomic analyses identified five feedback-component comparisons with stable positive directions and acute IL-3 induction of *Cish* and *Socs3*.

The BF-F3 cases show that agreement between identifiers or repetition across reporting locations can coexist with a name–identifier conflict (Iyer et al., 2022; Freed et al., 2017). These name–identifier conflicts warrant correction. Acquisition records linked to the experimental stock would help establish which material was used.

Connecting reported upstream origin and immediate receipt to an experimental stock calls for a transfer record. A panel-level test supports group coverage. The relevant profile, comparator and preparation link would support a preparation-specific interpretation. For Unser's Ba/F3-wt, the derivation record identifies an engineered STAT5A-wt clone. Supplementary Table S15 organizes these evidence needs by the relationship that requires clarification.

Construct verification can help interpret unexpected growth-factor independence. In a Ba/F3 transformation assay, sequencing detected IL7R Ins243PPCL contamination in both technical replicate flasks of an empty-vector control that developed factor-independent growth (Watanabe-Smith et al., 2017).

Mycoplasma reporting demonstrates why procedure, outcome and material must be read together. A negative status without a procedure, a procedure without an outcome and an explicit report that testing was not performed supply different information. In the paired comparison, Ba/F3-explicit attribution remained unestablished after source expansion. Unresolved assignments do not establish absence of testing. The additional source passages increased reporting coverage for groups that included Ba/F3.

The complementary expression analyses examined within-study differences in the context of the documented constructs, IL-3 conditions and reference groups. The TEL-FGFR1 feedback-component shift remained positive across scoring checks, whereas the directions of the CCDC6-RET and TPR-FGFR1 shifts depended on gene choice. In the documented GSE111292 and GSE185860 contrasts, construct and reported IL-3 condition covaried, so scoring stability does not isolate a construct effect. A construct-specific interpretation would require evidence separating construct status from cytokine exposure within a defined parental background.

*Cish* and *Socs3*, which had higher expression ranks in TEL-FGFR1 cells than in parental cells, were induced in the separate acute IL-3 contrast. In our primary reanalysis of the acute-response data (Nanou et al., 2017), *Stat5a* and *Stat5b* did not pass full-gene correction. Cytokine-associated transcriptional responsiveness cannot be judged from the significance of the regulator transcripts alone. The acute contrast does not identify the responsible regulatory factors. In earlier Ba/F3-β perturbations, STAT5A/B knockdown reduced IL-3 induction of *Cish* and *Socs3*, and STAT3 knockdown reduced *Socs3* induction (Basham et al., 2008).

The HiSeq-only sensitivity analysis changes both sample inclusion and design and cannot isolate an instrument effect or recover unknown culture batching. CAMERA compares each gene set with genes outside it, so strong gene-level responses need not yield competitive enrichment. No Hallmark set passed BH correction in the primary or HiSeq-only model. IL2–STAT5 signalling and TNFα signalling via NF-κB passed only in the unadjusted all-library fit.

Several design and source limits shape interpretation. B65 is a purposive register that partly overlaps the historical targeted track. The 8 November 2026 protocol retrospectively consolidated that search; a complete contemporaneous candidate-to-B65 selection ledger was not recovered. Close-reading distinctions were applied to the source passages that supported them, rather than uniformly recoded across B65. The source register and deposited transcriptomes have no shared experimental-preparation link. Their units also differ from SNP profiling of physical Ba/F3 material and cases submitted to an authentication service (Didion et al., 2014; Ralston and Haskayne, 2026). These collections cannot supply a common prevalence denominator. Unassessed supplements or typeset versions may contain evidence beyond the passages inspected.

For Ba/F3 research, a useful material description should identify parent and derivative, distinguish upstream origin from immediate receipt, and connect a reported test to its preparation, procedure, reference and result. Expression comparisons additionally require the construct, cytokine exposure and reference group. These elements make authentication and provenance evidence usable for the experiment being interpreted and build on existing cell-line reporting guidance (Geraghty et al., 2014; Weiskirchen, 2023).

## Data availability

The deposited expression datasets are available from NCBI GEO under GSE111292, GSE185860, GSE272597 and GSE79519. Source-linked documentary tables, coding rules, source locators and analysis code accompany this article in the Supplementary Material. Third-party publications and catalogue records remain subject to their original access and licensing conditions.

## Figure legends
**Figure 1. Literature mapping and documentary attribution.** **(A)** The archived Europe PMC/OpenAlex union contains 13,147 identifier-linked retrieval objects; 12,883 have title coordinates and 264 are unplotted. Overlays show overlapping retrieval and review sets. The 65 purposively selected coded records are linked to this archive by identifiers. Strict matching locates 63 records; P037 has a cautionary match and P003 no match. The linked magnifier locates the P008 and P024 examples shown in Figure 2. Map proximity represents title similarity. **(B)** Columns represent 65 records across eight topics and three overlapping attribution rules: A, any material; I, Ba/F3-inclusive; E, Ba/F3-explicit. Record identifiers alternate between two label bands while retaining their column alignment. Each of the 1,560 record–topic–rule cells retains the highest-priority assertion state (1 > ? > 0). State 1 denotes a definite topic report admitted by the material rule, including explicit nonperformance, status-only reports and supplier claims. The symbol ? denotes an eligible topic candidate or, under I/E, unresolved material attribution. State 0 covers uncaptured, outside-topic or rule-excluded statements. These states describe reporting, not assay completion or established stock identity. Right-hand bars separately count records displayed as 1 and ?; an assertion yielding ? can coexist with one yielding 1 in the ledger. The average-linkage hierarchy orders coded configurations; no distance scale is displayed. The upper class strip distinguishes identifier conflicts, supplier statements, ambiguous wording, scope exclusions and version exclusions. Source-scope categories can coexist. Lower bars count intact five-field statement-configuration types per record. The source tables retain 48 record profiles and 41 distinct intact five-field configurations, with 36/65 records containing at least one configuration (Supplementary Table S1; Figure 1 source data). The units are publication records and intact statement configurations.

**Figure 2. Source statements and the historical excerpt pilot.** Two source-statement examples distinguish an identifier conflict from reported origin and receipt; the right-hand matrix summarizes the historical excerpt pilot. P008 contrasts BaF3 in the article with BF-F3 in the retained ATCC comparator, both linked to HB-283. P024 separates ATCC origin from laboratory receipt for a grouped subject. A historical exploratory pilot shows 15 fixed excerpts for nine of twelve review targets selected after inspection. The display contains 135 cells, and all 180 cells are supplied. Shapes encode scope; M, P and R denote method described, purpose stated and result reported. P does not denote nonperformance. Question marks indicate ambiguity, crosses explicit nonperformance and grey dashes no qualifying statement located in that excerpt. Bars summarize four mutually exclusive statuses, with 15 excerpts per target. P056 uses an author manuscript; P050 retains published main Methods only. The pilot uses its own source windows and coding rules, separate from B65 W0, the W17 paired-window comparison and the 15-record sensitivity in Figure S5. Source data: source_data/historical_pilot/PILOT_DISPLAYED_135.tsv, PILOT_ALL_TARGETS_180.tsv and PILOT_SOURCE_CROSSWALK.tsv.

**Figure 3. Expression percentiles across study-specific Ba/F3 states.** (A) The heatmap shows within-sample expression percentiles for 18 selected genes in GSE111292, GSE272597 and GSE185860. Percentiles were calculated over 21,950 shared gene identifiers, including 17 of the selected genes; grey cells mark the exclusion of *Cd19* from that universe rather than zero expression. These ranks describe relative transcript expression, not pathway activity. Grey headers identify the reference group within each study, and n gives the number of sample labels in the deposited metadata: 15, six and 12 across the three studies, respectively. For GSE111292, the source study reports parental-with-IL-3 and Ba/F3-RTK-without-IL-3 culture as the default, including in the supplementary legend containing the RNA-seq panel (Jin et al., 2019). In GSE185860, MSCV cells received IL-3 whereas BCR-ABL1 and SFPQ-ABL1 cells did not. These contrasts therefore combine construct and reported culture conditions. (B) Component scores average the available gene percentiles within each component group and provide descriptive summaries of transcript ranks. Each score is shown as a change from its study-specific reference-group mean, with points for individual nonreference samples and diamonds for group means. Line segments span the group means obtained after omitting one available gene at a time within its component group and describe sensitivity to gene choice, not confidence intervals. Filled diamonds retain direction across mean/median scoring, study-specific/shared ranking universes and every single-gene omission; open diamonds are sensitive to at least one of these checks.

**Figure 4. Transcription following acute IL-3 restimulation.** (A) GSE79519 contains five libraries per condition from Ba/F3 samples labelled WT by the depositor. Cells underwent six hours of IL-3 deprivation, followed by either no restimulation or 30 minutes of restimulation with 10 ng/mL IL-3. (B) Three DESeq2 fits assess sensitivity to model specification and sample inclusion: the platform-adjusted primary, HiSeq-only and unadjusted models use the same cohort or a subset. Platform adjustment does not resolve culture-date effects. For ten selected genes, points show unshrunk log2(restimulated/deprived) fold changes, shapes distinguish the models and horizontal bars show approximate marginal 95% Wald confidence intervals. Filled markers indicate BH-adjusted P < 0.05 within each model’s complete finite-test gene family; open markers do not meet this threshold. (C) Competitive CAMERA tests covered 40 of the 50 gene sets in the frozen mouse Hallmark 2026.2.Mm collection. Tested sets overlapped the analysis universe by at least ten genes and at least 50% of their membership. Points show primary-model −log10(BH FDR), with BH adjustment across these 40 sets separately from the gene-level tests. None met FDR < 0.05; the dashed line marks this threshold.

## References

Almeida, J.L., Dakic, A., Kindig, K., Kone, M., Letham, D.L.D., Langdon, S., et al. (2019). Interlaboratory study to validate a STR profiling method for intraspecies identification of mouse cell lines. PLoS One 14, e0218412. doi: 10.1371/journal.pone.0218412.

ATCC (2026). BF-F3 (ATCC HB-283) product record. Available at: https://www.atcc.org/products/hb-283 (Accessed November 27, 2026).

Babic, Z., Capes-Davis, A., Martone, M.E., Bairoch, A., Ozyurt, I.B., Gillespie, T.H., et al. (2019). Incidences of problematic cell lines are lower in papers that use RRIDs to identify cell lines. eLife 8, e41676. doi: 10.7554/elife.41676.

Bairoch, A. (2018). The Cellosaurus, a Cell-Line Knowledge Resource. J Biomol Tech 29, 25-38. doi: 10.7171/jbt.18-2902-002.

Basham, B., Sathe, M., Grein, J., McClanahan, T., D’Andrea, A., Lees, E., and Rascle, A. (2008). In vivo identification of novel STAT5 target genes. Nucleic Acids Res 36, 3802–3818. doi: 10.1093/nar/gkn271.

Ben-David, U., Siranosian, B., Ha, G., Tang, H., Oren, Y., Hinohara, K., et al. (2018). Genetic and transcriptional evolution alters cancer cell line drug response. Nature 560, 325-330. doi: 10.1038/s41586-018-0409-3.

Benjamini, Y., and Hochberg, Y. (1995). Controlling the False Discovery Rate: A Practical and Powerful Approach to Multiple Testing. Journal of the Royal Statistical Society Series B: Statistical Methodology 57, 289-300. doi: 10.1111/j.2517-6161.1995.tb02031.x.

Bowen, G.A. (2009). Document analysis as a qualitative research method. Qual. Res. J. 9, 27–40. doi: 10.3316/QRJ0902027.

Brown, L.M., Hediyeh-Zadeh, S., Sadras, T., Huckstep, H., Sandow, J.J., Bartolo, R.C., et al. (2022). SFPQ-ABL1 and BCR-ABL1 use different signaling networks to drive B-cell acute lymphoblastic leukemia. Blood Adv 6, 2373-2387. doi: 10.1182/bloodadvances.2021006076.

Casirati, G., Cosentino, A., Mucci, A., Salah Mahmoud, M., Ugarte Zabala, I., Zeng, J., et al. (2023). Epitope editing enables targeted immunotherapy of acute myeloid leukaemia. Nature 621, 404-414. doi: 10.1038/s41586-023-06496-5.

Castanza, A.S., Recla, J.M., Eby, D., Thorvaldsdóttir, H., Bult, C.J., and Mesirov, J.P. (2023). Extending support for mouse data in the Molecular Signatures Database (MSigDB). Nat Methods 20, 1619-1620. doi: 10.1038/s41592-023-02014-7.

Cheng, J., Roden, C.A., Pan, W., Zhu, S., Baccei, A., Pan, X., et al. (2016). A Molecular Chipper technology for CRISPR sgRNA library generation and functional mapping of noncoding regions. Nat Commun 7, 11178. doi: 10.1038/ncomms11178.

Daley, G.Q., and Baltimore, D. (1988). Transformation of an interleukin 3-dependent hematopoietic cell line by the chronic myelogenous leukemia-specific P210bcr/abl protein. Proc Natl Acad Sci U S A 85, 9312-9316. doi: 10.1073/pnas.85.23.9312.

Didion, J.P., Buus, R.J., Naghashfar, Z., Threadgill, D.W., Morse, H.C., and de Villena, F.P.M. (2014). SNP array profiling of mouse cell lines identifies their strains of origin and reveals cross-contamination and widespread aneuploidy. BMC Genomics 15, 847. doi: 10.1186/1471-2164-15-847.

European Nucleotide Archive (2026). Read-run metadata for study PRJNA316076. Available at: https://www.ebi.ac.uk/ena/browser/view/PRJNA316076 (Accessed November 29, 2026).

Freed, D.M., Bessman, N.J., Kiyatkin, A., Salazar-Cavazos, E., Byrne, P.O., Moore, J.O., et al. (2017). EGFR Ligands Differentially Stabilize Receptor Dimers to Specify Signaling Kinetics. Cell 171, 683-695.e18. doi: 10.1016/j.cell.2017.09.017.

Freshney, R.I. (2002). Cell line provenance. Cytotechnology 39, 55–67. doi: 10.1023/A:1022949730029.

Geeraerts, S.L., Kampen, K.R., Rinaldi, G., Gupta, P., Planque, M., De Cremer, K., et al. (2020). Repurposing the antidepressant sertraline as SHMT inhibitor to suppress serine/glycine synthesis addicted breast tumor growth. bioRxiv [preprint], version posted June 13, 2020. doi: 10.1101/2020.06.12.148395.

Geeraerts, S.L., Kampen, K.R., Rinaldi, G., Gupta, P., Planque, M., Louros, N., et al. (2021). Repurposing the antidepressant sertraline as SHMT inhibitor to suppress serine/glycine synthesis addicted breast tumor growth. Mol Cancer Ther 20, 50–63. doi: 10.1158/1535-7163.MCT-20-0480.

Geraghty, R.J., Capes-Davis, A., Davis, J.M., Downward, J., Freshney, R.I., Knezevic, I., et al. (2014). Guidelines for the use of cell lines in biomedical research. British Journal of Cancer 111, 1021–1046. doi: 10.1038/bjc.2014.166.

Grimmer, J., and Stewart, B.M. (2013). Text as data: The promise and pitfalls of automatic content analysis methods for political texts. Polit. Anal. 21, 267–297. doi: 10.1093/pan/mps028.

Iyer, S.R., Odintsov, I., Schoenfeld, A.J., Siau, E., Mattar, M.S., de Stanchina, E., et al. (2022). MYC promotes tyrosine kinase inhibitor resistance in ROS1 fusion-positive lung cancer. Mol Cancer Res 20, 722-734. doi: 10.1158/1541-7786.MCR-22-0025.

Jin, N., Bi, A., Lan, X., Xu, J., Wang, X., Liu, Y., et al. (2019). Identification of metabolic vulnerabilities of receptor tyrosine kinases-driven cancer. Nat Commun 10, 2701. doi: 10.1038/s41467-019-10427-2.

Kampa-Schittenhelm, K.M., Heinrich, M.C., Akmut, F., Döhner, H., Döhner, K., and Schittenhelm, M.M. (2013). Quizartinib (AC220) is a potent second generation class III tyrosine kinase inhibitor that displays a distinct inhibition profile against mutant-FLT3, -PDGFRA and -KIT isoforms. Mol Cancer 12, 19. doi: 10.1186/1476-4598-12-19.

Liberzon, A., Birger, C., Thorvaldsdóttir, H., Ghandi, M., Mesirov, J.P., and Tamayo, P. (2015). The Molecular Signatures Database Hallmark Gene Set Collection. Cell Systems 1, 417-425. doi: 10.1016/j.cels.2015.12.004.

Love, M.I., Huber, W., and Anders, S. (2014). Moderated estimation of fold change and dispersion for RNA-seq data with DESeq2. Genome Biol 15, 550. doi: 10.1186/s13059-014-0550-8.

Lv, M., Shangguan, W., Zhao, Q., Li, Y., Zhao, Q., and Li, F. (2025). Protein kinase B inhibitors enhance the sensitivity of translocated promoter region-fibroblast growth factor receptor 1 cells to fibroblast growth factor receptor 1 inhibitor-induced apoptosis. J Int Med Res 53, 3000605251362968. doi: 10.1177/03000605251362968.

Manning, C.D., Raghavan, P., and Schütze, H. (2008). Introduction to Information Retrieval. Cambridge: Cambridge University Press. doi: 10.1017/CBO9780511809071.

McInnes, L., Healy, J., and Melville, J. (2018). UMAP: Uniform manifold approximation and projection for dimension reduction. arXiv:1802.03426. doi: 10.48550/arXiv.1802.03426.

Melgar, K., Walker, M.M., Jones, L.M., Bolanos, L.C., Hueneman, K., Wunderlich, M., et al. (2019). Overcoming adaptive therapy resistance in AML by targeting immune response pathways. Sci. Transl. Med. 11, eaaw8828. doi: 10.1126/scitranslmed.aaw8828.

Moreau, L., and Missier, P., eds. (2013). PROV-DM: The PROV Data Model. W3C Recommendation, 30 April 2013. https://www.w3.org/TR/prov-dm/.

Nanou, A., Toumpeki, C., Lavigne, M.D., Lazou, V., Demmers, J., Paparountas, T., et al. (2017). The dual role of LSD1 and HDAC3 in STAT5-dependent transcription is determined by protein interactions, binding affinities, motifs and genomic positions. Nucleic Acids Res 45, 142-154. doi: 10.1093/nar/gkw832.

National Center for Biotechnology Information Gene Expression Omnibus (2016). GSE79519: The dual role of LSD1 and HDAC3 in STAT5-dependent transcription is determined by protein interactions, binding affinities, motifs and genomic positions. Available at: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE79519.

National Center for Biotechnology Information Gene Expression Omnibus (2020). GSE111292: RNA-Seq analysis of murine pro-B BAF3 cells transfected with oncogenic form of receptor tyrosine kinases [dataset]. Available at: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE111292.

National Center for Biotechnology Information Gene Expression Omnibus (2021). GSE185860: SFPQ-ABL1 and BCR-ABL1 utilise different signalling networks to drive B-cell acute lymphoblastic leukaemia [dataset]. Available at: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE185860.

National Center for Biotechnology Information Gene Expression Omnibus (2024). GSE272597: Gene expression profile of Baf3 cells overexpressing TPR-FGFR1 fusion gene [dataset]. Available at: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE272597.

Oste, D.J., Pathmendra, P., Richardson, R.A.K., Johnson, G., Ao, Y., Arya, M.D., et al. (2024). Misspellings or “miscellings”—Non‐verifiable and unknown cell lines in cancer research publications. Intl Journal of Cancer 155, 1278-1289. doi: 10.1002/ijc.34995.

Ralston, E., and Haskayne, C. (2026). Cell line authentication: a commercial service provider perspective. Frontiers in Cell and Developmental Biology 14, 1843943. doi: 10.3389/fcell.2026.1843943.

Sakuragi, T., Kanai, R., Tsutsumi, A., Narita, H., Onishi, E., Nishino, K., et al. (2021). The tertiary structure of the human Xkr8-Basigin complex that scrambles phospholipids at plasma membranes. Nat Struct Mol Biol 28, 825-834. doi: 10.1038/s41594-021-00665-8.

Sanda, T., Tyner, J.W., Gutierrez, A., Ngo, V.N., Glover, J., Chang, B.H., et al. (2013). TYK2-STAT1-BCL2 Pathway Dependence in T-Cell Acute Lymphoblastic Leukemia. Cancer Discov 3, 564–577. doi: 10.1158/2159-8290.CD-12-0504.

Steegen, S., Tuerlinckx, F., Gelman, A., and Vanpaemel, W. (2016). Increasing transparency through a multiverse analysis. Perspect. Psychol. Sci. 11, 702–712. doi: 10.1177/1745691616658637.

Tai, J. (2024). Comments on the use of incorrect cell lines in experiments. International Immunopharmacology 141, 112970. doi: 10.1016/j.intimp.2024.112970.

Unser, S. (2018). Chromatin alterations during transformation of B cells by a constitutively active mutant of STAT5. Doctoral dissertation, University of Regensburg.

Wang, M., Yang, J.C.-H., Mitchell, P.L., Fang, J., Camidge, D.R., Nian, W., et al. (2022). Sunvozertinib, a Selective EGFR Inhibitor for Previously Treated Non–Small Cell Lung Cancer with EGFR Exon 20 Insertion Mutations. Cancer Discov 12, 1676–1689. doi: 10.1158/2159-8290.CD-21-1615.

Watanabe-Smith, K., Godil, J., Agarwal, A., Tognon, C., and Druker, B. (2017). Analysis of acquired mutations in transgenes arising in Ba/F3 transformation assays: findings and recommendations. Oncotarget 8, 12596–12606. doi: 10.18632/oncotarget.15392.

Weiskirchen, R. (2023). Research reporting guidelines for cell lines: more than just a recommendation. Annals of Translational Medicine 11(12), 421. doi: 10.21037/atm-23-1208.

Wu, D., and Smyth, G.K. (2012). Camera: a competitive gene set test accounting for inter-gene correlation. Nucleic Acids Research 40, e133. doi: 10.1093/nar/gks461.

Zaaijer, S., Groen, S.C., and Sanjana, N.E. (2021). Tracking cell lineages to improve research reproducibility. Nat. Biotechnol. 39, 666–670. doi: 10.1038/s41587-021-00928-1.
