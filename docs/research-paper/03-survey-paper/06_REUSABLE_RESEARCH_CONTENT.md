# Reusable research content and integration recommendations

This is an evidence-based reuse plan, not text for the final Springer paper. The previous manuscript is supplied as DOCX; publication status and equivalence to a PDF are **NOT VERIFIED**. Reuse concepts, definitions and evidence after correction; write fresh prose and cite the actual source of each literature claim. Do not reproduce the old abstract, paragraphs or benchmark table wholesale.

## Section-by-section reuse decisions

| Candidate content and source | Decision | Conditions for responsible technical reuse |
|---|---|---|
| Motivation: accessible communication practice, P006 | **Retain with evidence** | Distinguish the project's intended audience from a recruited study population. Independently source cost/access statements; do not assert population-level benefit from a prototype. |
| Fragmented-tool problem, P007/P028-P035 | **Narrow substantially** | Integrated prior art exists. Define a measurable gap such as robustness and calibration of component-level feedback under missing/noisy inputs in a specified practice task. |
| Five survey contributions, P009-P014 | **Rewrite** | A literature taxonomy/design protocol can inform background. The new paper's contributions must reflect its own implementation and evaluation, not relabel a proposal as a completed experiment. |
| ASR and disfluency literature, P017-P019 | **Retain selectively after correction** | Use the 23-paper analyses and original pages. Restore pooled/speaker-wise distinctions, model configurations, validation labels and timing boundaries. |
| Expression/multimodal literature, P021 | **Retain with construct limits** | Distinguish expression classification, geometry, gaze proxies, usability and psychological inference. SpeechAI does not implement trained emotion inference. |
| Interview/learning/therapy literature, P023-P027 | **Retain as neighboring applications** | Compare function and evaluated endpoints; avoid importing diagnostic or clinical scope. Separate secondary reviews from primary experiments. |
| Gap table T02 | **Rebuild** | Add survey locator, literature support, implemented limitation and proposed experiment. Remove absolute first/unified/closed-loop claims. |
| Proposed Fig. 1, P054 | **Future architecture only** | Label streaming workers, BERT/RoBERTa, MFCC and DeepFace as proposed. Use a separately drawn current upload/poll architecture for methods. |
| Normalized six-score definition, P057-P059 | **Partial reuse** | Explain unavailable G/V, placeholder E, proxy P, fixed weights and dynamic renormalization. It is not a validated six-domain assessment. |
| Filler density and pause/rate definitions, Equations 2-4/15 | **Correct then retain where used** | Fix seconds/minutes in Equation 4; define tokenization, gaps, thresholds, empty inputs and temporal extent. Differentiate audio and video formulas. |
| WER/classification metrics, Equations 5-9 | **Evaluation plan or actual measured methods only** | Specify references, positive class, averaging, zero cases, speaker splits and uncertainty. Do not imply classifiers were evaluated merely because the formulas are present. |
| Human-score MAE/RMSE, Equations 10-11 | **Future protocol** | No expert-rated dataset is established. Current proxy-target evaluation must be described separately. |
| Latency and RTF, Equations 12-13 | **Retain with instrumentation** | Define input/feedback events and included stages. Existing worker RTF cannot stand in for upload-to-visible-feedback latency. |
| Generic min-max Equation 14 | **Restrict** | Appropriate for specified bounded mappings; local regression targets use z-scores. No claimed generic calibrator should appear without code. |
| Four-term fluency Equation 16 | **Video methods only** | Cite actual equal weights and constants. Audio heuristic/local regression use different definitions. |
| Candidate data table T03 | **Future evaluation resources** | Verify access, licenses, participant counts, source corpus roles and annotation compatibility. Do not present candidate corpora as used in a completed experiment. |
| Heterogeneous benchmark table T04 | **Replace with task-specific comparison** | Include protocol/endpoint caveats; no unified accuracy ranking or transferred SpeechAI result. |
| Proposed procedure P104-P114 | **Split implemented and future** | Keep actual batch flow in methods; stream synchronization, independent workers and human calibration belong to future scope. |
| Limitations P115-P116 | **Retain and strengthen** | Add proxy labels, row-random split, score-source mismatch, fixed emotion, security/ownership issues and scoped timing. |
| Future work P117-P119 | **Prioritize** | First establish valid outputs, reproducible evaluation and secure data handling; multilingual adaptation and AR/VR are later extensions. Ill-defined bodily-function language has no operational algorithm and should be omitted. |
| Conclusion P121 | **Rewrite completely** | State only what implementation and experiments establish. No proven resolution of integration gaps or therapeutic benefit is currently supported. |
| References P123-P151 | **Use corrected controlled records** | Keep existing verified 23-entry BibTeX unchanged as input; apply report 05 corrections in a future paper bibliography. Two extra primary identities remain unresolved. |

## Defensible research framing

The implemented system addresses the engineering problem of collecting practice recordings, deriving speech and visible-behavior proxies, generating component feedback and preserving session history in an integrated web application. A credible empirical question is whether those proxies and their presentation agree with independent annotations and improve feedback usefulness under stated conditions. That question is supported by code and the supplied literature; an assertion that the system treats speech disorders is not.

Potential contributions are hypotheses to test, not novelty claims:

1. An explicit audit of three score paths, their temporal extent and their calibration against the same independent rubric.
2. Missingness-aware multimodal feedback evaluated against speech-only and fixed/default fusion, with actual unavailable signals masked rather than favorable placeholders.
3. A reproducible pipeline evaluation separating ASR quality, event correctness, visual observables, feedback usefulness and user-visible latency.
4. A practice interface that exposes component provenance and uncertainty, assessed through a controlled usability/usefulness study.

Some of these require future code changes and experiments; this documentation task makes neither. Literature comparison is needed before claiming any as new. Existing multimodal systems, event classifiers and practice assistants are substantive prior art.

## Evidence that can be used now versus evidence still needed

| Evidence category | Available now | Permitted interpretation | Still needed |
|---|---|---|---|
| Implementation | Source functions, routes, UI flows and score constants | Descriptive system/methods account with exact source evidence | Pinned runnable environment and executed integration checks for runtime claims |
| Local model artifact | Training history/checkpoint references and metadata counts documented in project analysis | Historical proxy-target training/validation description | Provenance, speaker grouping, leakage checks, independent labeled test and uncertainty |
| Literature | 23 supplied-paper analyses, matrix and verified identities | Critical bounded related-work synthesis | Reproducible search update before systematic/comprehensive coverage or novelty assertions |
| Arithmetic | Five isolated scoring checks in this audit | Deterministic code behavior on synthetic inputs | Annotated real recordings to establish correctness and validity |
| Human outcomes | Proposed rubrics and measures only | Future evaluation plan | Recruitment, consent, raters, agreement, sample-size rationale and collected outcomes |
| Performance | Worker timing code and design settings | Instrumentation description with exclusions | Repeated cold/warm measurements, end-to-end percentiles, hardware and concurrency |
| Security/privacy | Static limitations identified | Constraints on deployment/readiness claims | Fixes and independent checks; consent, retention, deletion and access-control evidence |

## Suggested structure for the later paper

A later paper could present: motivation and scoped research questions; critical related work grouped by task; implemented architecture and component provenance; exact scoring/model methods and limitations; reproducible evaluation protocol; results from newly conducted experiments; discussion and threats to validity; conclusions bounded by findings. This outline is preparation only, not a draft of that paper.

For each prospective result row, record task, dataset version/license, unique speaker grouping, split seed and identifiers, target provenance, model/checkpoint, score path, fallback conditions, hardware, preprocessing and confidence interval. Freeze thresholds on development data. Report native units (WER fraction/percent, count MAE, WPM error, event F1, milliseconds, usability scale) rather than converting all quantities into generic accuracy.

## Claims and wording to avoid

Avoid claims of validated therapy, diagnosis, clinical severity, psychological emotion, real-time streaming, six fully functioning dimensions, superior accuracy, improved user skills, or first unified system until specific supporting evidence exists. Replace broad success language with an observable operation and its limitation: for example, landmark-derived camera-facing ratio, transcript-based repetition count, optional proxy regression score, or batch session report. Do not describe generic external generated advice as a trained in-house clinical model.

No ready-to-submit prose is provided here. The goal is to make later writing accurate, independently evidenced and distinct from the old manuscript.
