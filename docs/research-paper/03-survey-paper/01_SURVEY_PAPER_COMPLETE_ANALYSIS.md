# Complete analysis of the previous survey

Analysis date: 2026-11-12. Scope: source manuscript, all 19 core project-analysis chapters (00-18), their supplementary index, all 23 saved individual literature analyses, literature synthesis/matrix and verified bibliography, and targeted implementation checks. This is an audit and integration guide, not a new research paper.

## Source identity and extraction limits

The requested PDF is **NOT PRESENT** in this directory. The supplied source is [the Word manuscript](Real-Time%20AI-Based%20Communication%20Skill%20Improvement%20System%20with%20Unified%20Speech%20Therapy%20Features.docx). Its title is *Real-Time AI-Based Communication Skill Improvement System with Unified Speech Therapy Features*. Publication venue, publication status, DOI, manuscript date, and equivalence to any previously distributed PDF are **NOT VERIFIED**. The author/affiliation table establishes manuscript attribution only; contact details are not reproduced here.

OOXML inspection recovered 157 body paragraphs, four tables (one author table and three research tables), one embedded architecture image, and 16 numbered plaintext equations. There are no OMML equation objects. Paragraph identifiers P001-P157 and table identifiers T01-T04 refer to [the extraction](survey_extraction.json); they are stable source locators, not PDF page numbers. Equation characters may reflect source typography; ambiguous notation is explicitly flagged. The architecture image was inspected visually: [source figure](source_visual_evidence/image1.png). Layout-dependent pagination and rendered Word line wrapping are **NOT VERIFIED**.

Evidence precedence: current executable source for implementation; original supplied research PDFs and saved verification records for literature; prior project analysis for context; manuscript prose for what was proposed. A DOI identity check does not validate experimental quality. Status terms are **implemented** (source path exists), **partial** (some path exists but advertised behavior incomplete), **proposed** (manuscript design), and **NOT VERIFIED** (insufficient evidence, including execution/performance).

## Extracted section inventory and critical assessment

All substantive content below is paraphrased. It should not be treated as replacement text for the original manuscript.

| Source location | Extracted subject | Assessment and integration decision |
|---|---|---|
| P001, T01 | Title and author affiliations | Title promises real-time operation and unified therapy; present application establishes neither streaming latency nor clinical efficacy. Rewrite any new title to match evaluated scope. |
| P003-P004 | Abstract and keywords | Describes a literature-informed multimodal framework and explicitly disclaims end-to-end experimental validation and measured accuracy/latency. This disclaimer is sound. The design should not become an implemented-system abstract unchanged. |
| P005-P014 | Introduction, motivation and five contributions | Communication practice, access barriers and fragmented tools are reasonable background. Cost/access and broad societal claims require appropriate external evidence. Contributions are a survey, layered design, scoring specification and proposed protocol, not demonstrated clinical advances. |
| P015-P017 | ASR literature | Whisper/Wav2Vec2 and regional-language resources are relevant. Boli's 4.55% versus 29.22% WER is a pooled result, not universal performance; speaker-wise values are 21.27% versus 55.81%. |
| P018-P019 | Disfluency literature | Acoustic features, pretrained representations and event detection remain relevant. The 88.3% Jouaiti result is attached to the wrong feature combination; 93.84% StutterNet is epoch-validation accuracy. See report 03. |
| P020-P021 | Facial expressions and multimodal feedback | These are relevant neighboring tasks, but expression labels are not inner emotional state. YOLO headline accuracy/mAP ambiguity remains unresolved. Jadhav's 67.37% face value is present in the source table, although omitted from the earlier curated summary. |
| P022-P023 | Communication/interview practice | AI/VR, Smart Prep, GNN cultural guidance and EaseTalk are useful comparators. A blanket claim that prior systems cover only school/work settings is contradicted by everyday-conversation EaseTalk. |
| P024-P025 | Therapy-oriented applications | Gamification and formant-based feedback can inform future scope. Engagement and therapeutic improvement are not established merely by showing application screens or reporting a short uncontrolled study. Azad's additional paper is outside the saved 23-paper corpus. |
| P026-P027 | Review evidence | The 231-study/16-disorder review supports dataset diversity and validation concerns. First-author attribution in prose is wrong: use Remya et al., not Raghuraman et al. Dysarthria review is secondary heterogeneous evidence. |
| P028-P035, T02 | Gap synthesis and Table I | Integration, language diversity, timing, scoring comparability and feedback evaluation are legitimate questions. Absence-of-all-integrated-systems claims are unsupported by SpeechMirror, StutterAI, EaseTalk and other cited tools. |
| P040-P059, Fig. 1 | Architecture and six-dimensional fusion | A proposed layered capture/gateway/worker/fusion/persistence/dashboard design. React/FastAPI/MongoDB and some feature extraction are implemented; WebSocket streams, separate workers, BERT/RoBERTa and DeepFace are not evidenced in current request paths. |
| P060-P066 | Filler/rate formulas and feedback | Filler density and threshold-based feedback have code counterparts. Equation 4 has an explicit time-unit inconsistency. Grammar-specific feedback remains proposed. |
| P068-P076, T03 | Dataset and preprocessing protocol | These are candidate resources and proposed evaluation preparation, not a completed survey dataset experiment. Speaker-independent splits are desirable but differ from the current model training script's row-random split. |
| P078-P097 | Metrics and latency | WER, classification metrics, MAE/RMSE, feedback latency and RTF are mathematically useful with correct labels and denominators. Human-reference score validation and end-to-end timing are proposed, not observed. |
| P098-P100, T04 | Literature benchmarks | Explicit literature-only disclaimer is correct. Values refer to different tasks, configurations, populations and endpoints; table is not a leaderboard. Several labels need correction. |
| P104-P114 | Proposed session workflow and normalization | Session-before-stream, parallel workers and live temporal fusion are proposed. Dynamic missing-modality weights partly exist in batch video, but fixed emotion/default features violate the intended evidence policy. Generic min-max normalization is not the local regression scaler. |
| P115-P119 | Limitations and future scope | Honest acknowledgement of absent end-to-end validation, uncalibrated weights, heterogeneous corpora and camera/culture effects should be retained. Indian-language, personalization, explainability, AR/VR and longitudinal studies remain future work. |
| P120-P121 | Conclusion | Claim that the framework resolves the gaps conflicts with the abstract/limitations admitting no evaluation. Replace achieved benefit with a design intention or a tested outcome, depending on future evidence. |
| P122-P151 | References | 29 entries; all 23 saved papers overlap by DOI, with six additional citations. Identity corrections and unresolved checks appear in report 05. |

## Table extraction and validation

| Manuscript object | Contents recovered | Valid use | Problems to resolve |
|---|---|---|---|
| T01 | Author and affiliation grid | Attribution context only | No publication status or external identity verification; do not reuse contact data. |
| T02 / printed Table I | Five gap rows: fragmented modules, regional-language data, timing, inconsistent scoring and detection-to-feedback loop | A starting taxonomy for research questions | Integrated precedents defeat an absolute integration gap; isolated approximately 200 ms timing does not validate streaming SpeechAI. Feedback-loop value is an empirical question. |
| T03 / printed Table II | Boli, FluencyBank, UCLASS, SEP-28k and AffectNet candidates | Evaluation-resource planning, subject to access/license/label checks | Boli's evaluated curated group must not be confused with all contributors. AffectNet 5,404 images is an evaluated subset in a cited experiment, not the complete dataset. No survey-owned evaluation is reported. |
| T04 / printed Table III | Seven benchmark rows spanning ASR, disfluency, facial/voice recognition and SpeechMirror usability | Contextual literature findings with explicit protocols | Pooled versus speaker-wise WER omitted; feature configuration and epoch-validation labeling wrong; accuracy versus mAP unresolved; SpeechMirror roughly 6/7 is usability, not a verified clinical or usefulness outcome. |

Do not average these benchmark rows, rank modalities by them, or copy their percentages into a SpeechAI results table. [Report 03](03_SURVEY_VS_23_PAPERS.md) supplies per-paper qualifications.

## Equation and algorithm extraction

The manuscript contains equations 1-16 at P058, P060, P061, P063, P080, P082-P085, P089-P090, P094, P096, P107, P110 and P112. They cover a weighted overall score, filler density/penalty, WPM, WER, binary accuracy/precision/recall/F1, score MAE/RMSE, end-to-end latency, RTF, min-max normalization, pause fraction and four-term fluency fusion. [Report 04](04_ARCHITECTURE_AND_EQUATION_VALIDATION.md) transcribes and checks each equation, its assumptions and its code correspondence.

No equation establishes validity of the underlying constructs. An algebraically bounded score is not automatically a valid pronunciation, grammar, fluency-severity or emotion assessment. Equation 1 has damaged/inconsistent weight notation; Equation 4 mixes seconds and minutes. The manuscript's human-reference MAE/RMSE are proposed, whereas local evaluation compares predictions to generated proxy targets.

## Claims that remain technically defensible

1. A modular application can combine speech and visible-behavior summaries with persisted practice history; current source supports a batch implementation of a subset of that design.
2. ASR errors can change downstream filler/repetition/text-match feedback. Independent event and reference-transcript evaluation is needed.
3. Multimodal availability, noise, camera framing, language and task variation can alter score interpretation; renormalization must be disclosed with missingness.
4. Published classification, WER, usability and clinical endpoints cannot be interchanged. Dataset/task/split/model/hardware context must accompany every numerical claim.
5. A development-only calibration process, speaker-disjoint test set, human-rating agreement and true end-to-end latency would improve evaluation credibility. These are recommendations, not completed results.
6. A coaching application must distinguish observable features from diagnosis, psychological inference and clinically demonstrated therapy. Current implementation supports proxy feedback, not those broader endpoints.

## Unsupported or contradictory content requiring action

| Claim class | Evidence | Required disposition |
|---|---|---|
| Real-time system achieved | Title and proposed Fig. 1 versus upload/poll implementation; no measured end-to-end distribution | Recast as batch prototype; retain streaming as future work unless implemented and measured. |
| Integration is absent in prior work | P007/P029-P032 versus SpeechMirror, StutterAI, EaseTalk and integrated learning systems | Narrow the gap to reproducible, calibrated, missingness-aware feedback in a defined setting. |
| Six validated dimensions | P057 versus G/V unpopulated, fixed emotion, ASR-confidence clarity | Document each score's producer and proxy meaning; exclude unsupported dimensions from scientific conclusions. |
| Superior accuracy/efficacy | Literature percentages and hypothetical protocol | **NOT VERIFIED** for SpeechAI. No new controlled result is established by this audit. |
| Framework resolves gaps | P121 versus P003/P116 | Rewrite as a proposal; do not claim causal benefit. |
| Representative regional/multidisorder coverage | Candidate datasets and cited studies versus English runtime configuration | **NOT VERIFIED**; use language- and task-specific study plans. |

## Provenance and scope safeguards

The saved literature extraction and completed Crossref verification were reused, not restarted. Supplemental checks were restricted to the six additional references and specific conflicting table values. [Input index](comparison_input_index.json), [DOI crosswalk](reference_mapping.json), [code anchors](source_evidence_locations.json), and [preservation snapshot](preservation_snapshot.json) support reproducibility. Main reports do not reproduce substantial manuscript passages. Application code, prior project/literature reports and the original Word file are outside the write scope.
