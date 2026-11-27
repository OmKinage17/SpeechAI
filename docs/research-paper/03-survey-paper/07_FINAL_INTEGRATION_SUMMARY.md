# Final integration summary and readiness report

Analysis date: 2026-11-12. **The requested seven reports are complete. No final Springer paper has been created.** This audit compares the old survey with 19 core project-analysis chapters, their additional index, all 23 individual paper analyses, saved literature syntheses/matrix/BibTeX, and targeted current source functions.

## Source limitation

No survey PDF exists in the supplied directory. The available source is the Word manuscript *Real-Time AI-Based Communication Skill Improvement System with Unified Speech Therapy Features*. It was inspected without modifying or converting the original. Evidence uses stable paragraph/table identifiers rather than invented PDF page numbers. Publication status, venue and equivalence to any external PDF are **NOT VERIFIED**.

Extraction recovered 157 body paragraphs, four tables (including author metadata), one architecture figure and 16 plaintext numbered equations. The figure was visually inspected. The main reports paraphrase the source rather than reproducing substantial passages. Contact details and application secrets are not reproduced in the reports.

## Main conclusions

1. **The survey is a proposal, not an experimental report.** Its abstract/limitations acknowledge no end-to-end validation, but its conclusion claims the gaps are resolved. Preserve the honest boundary and remove the achieved-benefit implication.
2. **Its streaming architecture differs materially from the implementation.** Current SpeechAI records/uploads media and runs batch analysis with status polling. Proposed WebSocket streams, separate language workers, BERT/RoBERTa, MFCC fusion and DeepFace are not established current components.
3. **The implementation has three distinct scoring paths.** Audio rules, optional adapted Wav2Vec2 regression and video fusion have different penalties, scales and temporal extents. They must be described and evaluated separately.
4. **Not all advertised dimensions are functional measurements.** Grammar/vocabulary lack producers; emotion contains fixed/default outputs; video clarity is ASR-confidence normalization. Missingness-aware fusion is partly implemented but does not by itself guarantee valid evidence.
5. **All 23 analyzed papers overlap with the survey bibliography.** Six additional references need separate treatment; two extra primary identities remain independently unverified. Bibliographic overlap does not mean the survey adequately covers the papers' limitations.
6. **Mathematical definitions need correction and implementation qualification.** Equation 4 mixes minutes and seconds; Equation 1 has inconsistent weight notation. Several valid evaluation formulas describe proposed human/classification experiments rather than completed measurements.
7. **The old benchmark table cannot support a SpeechAI superiority claim.** Feature configurations, epoch-validation labels, WER aggregation, accuracy/mAP and usability constructs require correction. Literature values remain literature values.
8. **A narrower empirical paper is feasible after evaluation.** The strongest direction is reliability/calibration/usefulness of observable component feedback in a defined practice setting, rather than unvalidated clinical therapy or first-integration claims.

## Research gaps supported jointly by survey, literature and implementation

These are researchable gaps within the supplied evidence, not proof of globally novel unsolved problems. Paper IDs refer to the saved individual analyses; pages refer to their original supplied PDFs.

| Gap / research question | Survey support | Literature support | Current project evidence | Reproducible next step and metric |
|---|---|---|---|---|
| Do transcript-derived events agree with acoustic annotations? | P017-P019, P078-P086 | PAPER_05 p. 4 shows WER aggregation effects; PAPER_09 pp. 3-4 uses acoustic/phoneme evidence; PAPER_08 p. 2 lacks formal detector testing | `analyze_speech`, `extract_speech_features` use ASR/rule/gap proxies | Independently annotate fillers, repetitions, pauses and reference text on speaker-disjoint recordings; WER, event precision/recall/F1, count/time errors, speaker bootstrap intervals. |
| Do generated proxy targets represent human-rated practice quality? | P087-P091 | PAPER_04 discusses heterogeneous targets; PAPER_22 pp. 6-11 separates clinical severity constructs | Six-output Wav2Vec2 regression and `evaluate.py` compare to supplied proxy metadata | Define a nonclinical rubric, collect blinded ratings, measure agreement first, then MAE/RMSE/correlation and calibration on untouched speakers. |
| Is multimodal fusion useful when signals are missing or poor? | P059/P106 | PAPER_19 pp. 8-9 discusses extraction error, uncertainty and information overload | `compute_overall_scores` renormalizes, but E/default windows can imply unavailable evidence | Compare speech-only, current fusion and genuine validity-masked fusion; missingness strata, human-rating error and feedback usefulness. Future alternative requires implementation. |
| Are score thresholds task- and speaker-appropriate? | P062/P113 | PAPER_05 p. 2 read/spontaneous differences; PAPER_03 culturally contextual methods; PAPER_19 p. 4 factor associations | Fixed filler/gaze thresholds, task WPM bands and three incompatible score paths | Freeze development thresholds; evaluate held-out tasks/accents/speakers; stratified MAE, rank agreement, calibration curves and score-source consistency. |
| Can generalization be demonstrated beyond row-random validation? | P075-P076 | PAPER_07 augmented/random chunks; PAPER_09 mixture splits; PAPER_12 pp. 3-5 split-sensitive gains | `speech_scoring_model/train.py::train_test_split` lacks enforced speaker grouping | Group by original speaker/session/augmentation ancestor; external-corpus test with deduplication and separate per-corpus results. No guessed target accuracy. |
| Are visual feedback labels observable and defensible? | P049/P116 | PAPER_11 metric ambiguity, PAPER_14 split ambiguity, PAPER_16 preliminary results, PAPER_19 domain limits | MediaPipe geometry exists; emotion distribution fixed and `r_neg` defaults zero | Annotate facing/posture/landmark quality; identity-disjoint conditions; detection coverage, angular/ratio error and subgroup robustness. Do not infer inner emotion. |
| Does reported RTF describe user-visible responsiveness? | P092-P097/P114 | PAPER_09 p. 4 feature/inference timing; PAPER_06 p. 5 pre-recorded feedback; PAPER_18 p. 5 API timings | `jobs.py` elapsed timing ends before persistence; polling interval 1.5 s; no streaming gateway | Record capture stop, upload, queue, cold/warm model, inference, persistence and visible feedback timestamps; median/p95 latency, scoped RTF, memory and concurrency. |
| Does advice improve usable practice outcomes? | P065-P066/P118-P119 | PAPER_08 no formal user trial; PAPER_10 n=8; PAPER_18 unclear denominator; PAPER_19 small usability study | Exercises/advice/history exist; no controlled prospective outcome data | Compare static advice versus current feedback with blinded usefulness ratings, task completion and nonclinical repeated-task outcomes; preregister design and sample rationale. |
| Is regional-language transfer supported? | P017/P119 | PAPER_01 p. 6 WER 53%; PAPER_05 uneven coverage; PAPER_15 no WER benchmark | Whisper runtime configured English; no verified Kannada/Malayalam adaptation | Establish language-specific licensed data and reference transcripts first, then evaluate or adapt on dev data; per-language speaker-wise WER and event metrics. This is future scope. |
| Can personalized recordings/history be evaluated safely and reproducibly? | P105 proposed authorized session; privacy details incomplete | Corpus/user-study limitations across PAPER_01/PAPER_05/PAPER_18 | Video bearer parsing/ownership/anonymous fallback concerns and incomplete governed lifecycle | Resolve authorization and retention before a user study; document consent, access tests, deletion and reproducibility artifacts. This is a prerequisite, not a new model contribution. |

## Prioritized outstanding tasks

| Priority | Task | Completion evidence required |
|---|---|---|
| P0 | Freeze implemented scope and select research question/population/task | Component-status table, dataset/label definitions, model/score path and version manifest |
| P0 | Resolve misleading/missing output semantics | Distinct unavailable versus zero/default values; consistent score/count/advice provenance; genuine validity masks before evaluating revised fusion |
| P0 | Address authorization and data lifecycle before participant collection | Verified identity/ownership checks, retention/deletion policy, consent and appropriate study review |
| P0 | Reconcile manuscript/bibliography discrepancies | Report 05 corrections applied to a future controlled bibliography; primary records for extra [10]/[23] or their explicit exclusion |
| P1 | Establish independent evaluation data and leakage controls | Speaker/session grouping, source corpus/license records, annotations, rater agreement and fixed held-out set |
| P1 | Run component and fusion baselines | Rules versus local regression for compatible targets; speech-only versus multimodal; no comparison of unrelated percentage endpoints |
| P1 | Measure performance across the actual request path | Repeated cold/warm timing and hardware/concurrency logs, user-visible latency distributions and scoped RTF |
| P1 | Assess feedback usefulness with a defined nonclinical rubric | Recruitment/sample rationale, blinded independent outcomes, uncertainty and failure cases |
| P2 | Verify wider prior-art/search coverage before novelty language | Search dates/queries/databases, inclusion criteria and comparisons with relevant integrated systems |
| P2 | Add multilingual, learned visual/language or streaming modules if required | Actual implementation, pinned models, task-specific data and separate evaluation before moving future features into methods |

No projected result, target percentage or estimated improvement is reported as measured. These priorities propose work; this audit changes no application behavior.

## Readiness assessment

| Area | Status | Interpretation |
|---|---|---|
| Previous-manuscript structural extraction | Complete for available DOCX | PDF-specific layout/page claims remain unavailable. |
| Comparison with 19 project chapters | Complete, plus supplementary index | One prior prose error is explicitly corrected: audio duration fallback is 1 second, not verified WAV duration. |
| Comparison with 23 individual papers and matrix | Complete | All identities overlap; scientific caveats and original discrepancy notes preserved. |
| Reference audit | Complete within stated access limits | 23 saved identities reused; extra [10]/[23] independently **NOT VERIFIED**. No false claim of a fully verified 29-entry bibliography. |
| Architecture/equation audit | Complete | All 16 numbered equations checked; proposal/implementation boundaries stated. |
| Deterministic scoring validation | Five isolated checks passed | Synthetic arithmetic/branch tests, not end-to-end or real-data evaluation. |
| Production/runtime verification | **NOT VERIFIED by this audit** | No model downloads, server/database execution, deployment test or throughput benchmark was performed. |
| Clinical, learning or comparative efficacy | **NOT VERIFIED** | No independent controlled SpeechAI result supplied or generated. |
| Novelty and systematic-review completeness | **NOT VERIFIED** | Requires broader reproducible search and measured contribution. |
| Ready to draft an evidence-complete empirical Springer paper | **Not yet** | Background/methods preparation is available; independent evaluation and validated outcomes remain required. No publisher acceptance/readiness guarantee is implied. |

## Index of completed reports

| File | Purpose |
|---|---|
| [01_SURVEY_PAPER_COMPLETE_ANALYSIS.md](01_SURVEY_PAPER_COMPLETE_ANALYSIS.md) | Paraphrased extraction of all major sections, tables, equations and claims; validity/contradiction audit |
| [02_SURVEY_VS_PROJECT_COMPARISON.md](02_SURVEY_VS_PROJECT_COMPARISON.md) | All 19 chapter comparisons, feature-by-feature implemented/proposed boundary and current-source corrections |
| [03_SURVEY_VS_23_PAPERS.md](03_SURVEY_VS_23_PAPERS.md) | All 23 individual comparisons, benchmark qualifications and thematic omissions |
| [04_ARCHITECTURE_AND_EQUATION_VALIDATION.md](04_ARCHITECTURE_AND_EQUATION_VALIDATION.md) | Proposed/current Mermaid diagrams, all 16 equations, three score paths and deterministic validation |
| [05_REFERENCE_CROSSCHECK.md](05_REFERENCE_CROSSCHECK.md) | Complete 29-entry DOI/BibTeX crosswalk, author/version corrections and six-extra-reference limits |
| [06_REUSABLE_RESEARCH_CONTENT.md](06_REUSABLE_RESEARCH_CONTENT.md) | Retain/rewrite/future/omit decisions, evidence boundaries and later-paper preparation |
| [07_FINAL_INTEGRATION_SUMMARY.md](07_FINAL_INTEGRATION_SUMMARY.md) | Jointly supported gaps, priorities, readiness and this index |

## Supporting audit artifacts

- [survey_extraction.json](survey_extraction.json): structural source evidence with stable P/T identifiers and original source hash. Raw source extraction is an audit artifact, not prose recommended for reuse.
- [survey_extracted_text.txt](survey_extracted_text.txt): linear extraction for local crosschecking; reports use paraphrases.
- [source figure](source_visual_evidence/image1.png): extracted architecture image, visually inspected.
- [comparison_input_index.json](comparison_input_index.json): inventory/hashes/headings of all compared project chapters and individual literature analyses, with matrix/BibTeX counts.
- [reference_mapping.json](reference_mapping.json) and [citation_occurrences.json](citation_occurrences.json): identity mapping and body-citation syntax checks.
- [source_evidence_locations.json](source_evidence_locations.json): exact source-file/function/line search anchors supporting current implementation findings.
- [validate_scoring_evidence.py](validate_scoring_evidence.py) and [scoring_validation_results.json](scoring_validation_results.json): isolated reproducible arithmetic fixtures with source hashes.
- [preservation_snapshot.json](preservation_snapshot.json) and [final_validation.json](final_validation.json): before/after integrity evidence and final report/link checks. The final validation file is generated after these reports are saved.

Every new output resides in `research-paper/03-survey-paper/`. Original source, application code and prior analyses are preserved; final hash checks are recorded in the validation artifact. No further PDF extraction or repeated completed Crossref batch was necessary.
