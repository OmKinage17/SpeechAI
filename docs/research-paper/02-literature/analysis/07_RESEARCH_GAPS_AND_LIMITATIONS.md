> Bounded review of the 23 supplied PDFs. Citations use 1-based local pages. Gaps describe evidence in this collection; they do not establish global absence, novelty or SpeechAI superiority.

# Research gaps and limitations

## Evidence-supported gap matrix

| ID | Gap supported by the reviewed material | Specific source evidence | SpeechAI status from existing project analysis | Research task proposed |
|---|---|---|---|---|
| G01 | Independent speaker/domain generalization remains unresolved | PAPER_12 p. 2 discusses speaker-dominated podcasts and recommended partitions; p. 5 evaluates FluencyBank; PAPER_09 pp. 3-4 notes poor transfer from small corpora; PAPER_05 pp. 3-4 uses external Boli testing | Random row validation; no verified external benchmark or saved grouped split | Group by speaker/episode/parent recording, audit overlapping clips, and test an independent corpus |
| G02 | Target definitions do not automatically measure clinical constructs | PAPER_02 pp. 3-5 measures vowel acoustics; PAPER_22 pp. 2-5 distinguishes severity, intelligibility and clinical assessment; PAPER_05 pp. 1-3 supplies annotated event types | Mixed binary/vote/count targets, heuristic clarity and pseudo-WER; ASR mismatch presented as pronunciation | Define direct target labels and annotation agreement; separately evaluate proxy prediction and human construct validity |
| G03 | Imbalance and ambiguous labels affect conclusions | PAPER_05 p. 4 contrasts balanced/imbalanced F1; PAPER_12 pp. 2, 5 discusses ambiguous labels and class imbalance; PAPER_21 pp. 5-10 uses SMOTE but incompletely specifies its evaluation order | Heterogeneous source targets and row sampling; neither stratified grouping nor valid event counts established | Reconcile source labels; compare weighting/sampling inside training folds only; report class-specific support and coverage |
| G04 | More features or stages are not uniformly better | PAPER_07 pp. 3-4 favors CNN/weighted MFCC in one setup; PAPER_06 pp. 4-6 favors its hybrid; PAPER_09 pp. 3-4 and PAPER_12 p. 5 show metric-dependent effects | Attention/fine-tuning/fusion exist but no controlled incremental-gain study | Compare simple baselines and component ablations under the same task and split |
| G05 | Usable advice and safer practice are distinct from lower event counts | PAPER_08 pp. 1-3 emphasizes participation, permits voluntary stuttering and excludes AI therapy advice; PAPER_18 pp. 5-6 reports satisfaction but no fully specified independent outcome | AI pathologist-style advice, numeric fluency and rewards exist; no validated safety/usefulness protocol | Blinded qualified-rater review of feedback; measure participation, appropriateness and adverse responses separately from event counts |
| G06 | Multimodal factors require context, uncertainty and validation | PAPER_19 p. 4 reports corpus-specific associations; pp. 8-9 discusses complexity and extraction errors; PAPER_11 pp. 4-5 has conflicting metric labels; PAPER_16 pp. 5-6 remains preliminary | Landmark facing/posture are proxies; emotion distribution is hard-coded and affects nominal score; some missing-data defaults appear as measurements | Mark unavailable dimensions honestly, validate observable visual behaviors and test human-rating agreement; do not infer internal emotion from placeholders |
| G07 | Learning/clinical benefit needs independent participant outcomes | PAPER_08 pp. 2-3 has no formal study with people who stutter; PAPER_10 pp. 2, 5 uses eight learners and noise-adjusted scores; PAPER_13 pp. 5-6 has a tiny illustrative classification description | No controlled usability/intervention study; dashboard mastery/change values are product heuristics | Establish ethics/consent, a powered participant-level design, independent ratings and original outcome data |
| G08 | Runtime feasibility requires complete measurement | PAPER_09 p. 4 separates feature and model timings; PAPER_06 pp. 4-5 distinguishes configured auditory delay from response latency; PAPER_18 p. 5 reports application response time | Video timing fields exist but no verified end-to-end benchmark; blocking work in async paths and process-local cache | Instrument cold/warm, upload/queue/feature/model/provider/persistence/UI time, resource use and failure rates |
| G09 | Language, task and participant representation remain limited | PAPER_01 pp. 3-7 reports Malayalam adaptation and high WER; PAPER_05 pp. 2-4 has uneven languages; PAPER_15 p. 4 is a growing Kannada corpus; reviews PAPER_04 pp. 14-19 and PAPER_22 pp. 11-12 discuss diversity | English backend and en-IN live display; Indian-English or multilingual superiority is unverified | Evaluate lawful, consented strata and task-matched references; implement any new language pathway before claiming support |
| G10 | Reproducibility and reporting consistency need active audit | PAPER_03 p. 4 has inadequately specified task/baselines; PAPER_14 p. 4 swaps prose/table split labels; PAPER_17 p. 5 says zero latency while listing seconds; PAPER_21 pp. 8-10 has incompatible units/endpoints | Python/model revisions and training provenance insufficiently pinned; checkpoint existence is not reproduction | Version data/code/config/models; preserve per-item outputs; reconcile source discrepancies rather than choosing favorable values |

## How these gaps relate to possible contributions

A defensible contribution could be a reproducible evaluation showing how an existing practice pipeline behaves with independent event labels, grouped splits, explicit missingness and traceable feedback. That is a proposed research direction. This review does not establish that no prior system has done it, or that SpeechAI already closes these gaps.

The strongest candidate questions are whether acoustic gap rules add value beyond lexical detection; whether a pretrained acoustic regressor learns meaningful targets beyond source-specific label formulas; whether visual cues improve useful reflection without fabricated scores; and whether feedback is useful and appropriately scoped. Each question maps to implemented components, but each needs new measurements.

## Evidence that prevents overclaiming

- Similar datasets are not identical tasks. PAPER_12 is a classifier; SpeechAI's six-output regression uses partly constructed labels. A common Wav2Vec2 backbone is not a comparable endpoint.
- SpeechMirror's nonsignificant watching-camera/pace associations (PAPER_19 p. 4) do not prove those behaviors never matter. They undermine a universal, uncalibrated weighting claim in this context.
- A correctly computed score can still lack construct validity. A rule maps input to output deterministically; this alone does not make clarity, mastery or clinical severity scientifically measured.
- A well-identified DOI does not validate results. All 23 registered identities were checked earlier; contradictory numeric content remains contradictory.
- No paper in the supplied set directly evaluates the current SpeechAI application or supplies evidence for its clinical efficacy, security, latency or novelty.

## Limitations of this literature review

1. **Selection:** the user supplied the PDFs. Search strategy, retrieval history, excluded studies and representativeness of the 23-paper collection are unknown. This is not a field-complete systematic review or meta-analysis.
2. **Coverage:** the collection is concentrated in IEEE publications and includes demos, prototypes, corpus papers, reviews and experiments. Venue identity is not used as a quality score.
3. **Source readability:** pypdf recovered body text, including rotated pages, but does not guarantee faithful equations, figures or multi-column tables. Result graphics not explicitly checked visually remain pending. The review does not invent chart-derived values.
4. **Completeness:** PAPER_03 has five local pages against a six-page registered range. Missing publisher pages or an incorrect registry range must be resolved before calling that local version complete. Supplements were not supplied for every study.
5. **Bibliography:** Crossref may retain early-access or unusual name parsing. Final SpeechMirror issue metadata was chosen from the supplied journal version and corroborating institutional record. Other naming uncertainties remain disclosed.
6. **Scientific verification:** experiments were not reproduced. Hardware, model revisions, exact splits and clinical protocols are incomplete in several sources. Related-work quotations and review-level performance ranges are secondary evidence.
7. **Interpretation:** reviewer criticisms are in ferences from reporting, not accusations of misconduct. An unresolved typo or missing method detail is flagged rather than silently corrected.
8. **Synthesis:** no pooled effect estimate or performance ranking is justified across incompatible corpora, outcomes and protocols. The review makes no state-of-the-art, causal-benefit or novelty claim.

## Prioritized unresolved source questions

| Priority | Item | Required resolution |
|---|---|---|
| P0 | PAPER_03 pagination and benchmark provenance | Compare with complete publisher copy; identify graph task/labels and whether baselines share that task |
| P0 | PAPER_11 mAP/accuracy and impossible-looking threshold ordering | Inspect original result tables/plots and obtain corrected metric definitions |
| P0 | PAPER_14 training/validation/test labels | Resolve prose/table disagreement before citing any test result |
| P0 | PAPER_21 endpoints, units and SMOTE/fold protocol | Confirm model/code, data identity and actual evaluation denominator |
| P1 | PAPER_05 2.5/2.8 hours, split/model variants and current release | Check versioned dataset documentation and annotation procedure |
| P1 | PAPER_10 outcome perturbation and inferential statistics | Obtain raw versus noise-adjusted scores and participant-level analysis |
| P1 | PAPER_13/17/18/23 cohorts and evaluation detail | Recover named data, denominators, rubrics, independent test or user-study protocols |
| P1 | All graph-only and unverified tables | Visual inspection and double transcription before submission-level numerical reuse |

See [09_POTENTIAL_BASELINES_AND_EXPERIMENTS.md](09_POTENTIAL_BASELINES_AND_EXPERIMENTS.md) for proposed experiments and [11_REFERENCE_AND_CITATION_AUDIT.md](11_REFERENCE_AND_CITATION_AUDIT.md) for preserved citation decisions.
