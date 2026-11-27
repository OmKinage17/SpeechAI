# Previous survey versus all 23 analyzed papers

## Coverage and comparison method

DOI matching gives **23/23 overlap**: every paper in the saved literature corpus is present in the survey's 29-reference list. There are no missing corpus identities and no duplicate DOI entries within that list. Six survey references are additional rather than replacements: [10], [11], [23], [27], [28] and [29]. Their verification boundaries are in [report 05](05_REFERENCE_CROSSCHECK.md). The bibliography therefore needs correction and selective extension, not a wholesale restart.

The old survey is mostly a brief topical narrative. The saved individual analyses, [master matrix](../02-literature/analysis/02_MASTER_LITERATURE_MATRIX.csv), [thematic comparison](../02-literature/analysis/04_THEMATIC_RESEARCH_COMPARISON.md), [citation audit](../02-literature/analysis/11_REFERENCE_AND_CITATION_AUDIT.md), and original PDF page extractions add task definitions, dataset roles, model details, evaluation caveats and reproducibility limits. Completed Crossref checks were reused. Numeric statements below belong to the cited studies, never to SpeechAI unless explicitly stated.

## Individual-paper reconciliation

Each entry links the saved individual analysis and the verified DOI. Page numbers refer to the supplied research PDF, not the unavailable survey PDF. P/T locators refer to the survey DOCX extraction. This is a comparison with existing analysis, not a replacement of it.

### PAPER_01: AI-Based Communication Interface for Special Needs Children

Survey reference [2]; P017; regional-language support. [Saved analysis](../02-literature/analysis/01_INDIVIDUAL_PAPER_SUMMARIES/PAPER_01_ANALYSIS.md); [verified DOI](https://doi.org/10.1109/I2ITCON65200.2025.11210575).

The surveyed integrated Malayalam system is not merely an ASR resource. Whisper-small adaptation, expression CNN and mBART-50 chatbot are separate components. Reported WER is 53% (p. 6), not a general success claim. Engagement and effectiveness percentages lack an established denominator. SpeechAI does not implement Malayalam adaptation or this chatbot.

### PAPER_02: AI-Based English Vowel Formant Recognition and Pronunciation Correction Platform

Survey reference [24]; P025; formant-guided pronunciation. [Saved analysis](../02-literature/analysis/01_INDIVIDUAL_PAPER_SUMMARIES/PAPER_02_ANALYSIS.md); [verified DOI](https://doi.org/10.1109/ICISE-IE64355.2024.11025451).

The 62-person, three-week study (p. 5) is a study descriptor, not proof that pronunciation was solved. Most vowel-category precision/recall/F1 are said to exceed 80%, but exact learning gains and controlled causal evidence are not established. SpeechAI has no formant extraction, vowel-space or articulatory-feedback model.

### PAPER_03: AI-Driven Cross-Cultural Communication Enhancer for English Learners: Bridging Language and Cultural Understanding

Survey reference [19]; P023; culture-aware GNN feedback. [Saved analysis](../02-literature/analysis/01_INDIVIDUAL_PAPER_SUMMARIES/PAPER_03_ANALYSIS.md); [verified DOI](https://doi.org/10.1109/CISCT62494.2024.11134221).

Preserve the context-sensitivity motivation. Table I (p. 4) reports 95.1% accuracy, but target, splits and graph construction are insufficiently specified; cited classical baselines are not established as same-task comparisons. Five local pages versus Crossref 1-6 remains unresolved. SpeechAI has no GNN/cultural inference.

### PAPER_04: Artificial Intelligence for Speech Classification and Enhancement of Speech and Language Disorders: Techniques, Applications, and Future Directions

Survey reference [25]; P027; broad disorder review. [Saved analysis](../02-literature/analysis/01_INDIVIDUAL_PAPER_SUMMARIES/PAPER_04_ANALYSIS.md); [verified DOI](https://doi.org/10.1109/ACCESS.2025.3620114).

231 studies covering 16 disorders (pp. 1, 7-8) support heterogeneity, representation and clinical-validation concerns. Correct prose attribution to Remya et al. This is secondary evidence, not a pooled model leaderboard or validation of SpeechAI.

### PAPER_05: Boli: A dataset for understanding stuttering experience and analyzing stuttered speech

Survey reference [4]; P017, T03, T04; Boli. [Saved analysis](../02-literature/analysis/01_INDIVIDUAL_PAPER_SUMMARIES/PAPER_05_ANALYSIS.md); [verified DOI](https://doi.org/10.1109/ICASSP49660.2025.10888349).

Retain pooled Whisper/Wav2Vec2 WER 4.55%/29.22%, but add speaker-wise 21.27%/55.81% from Table VI (p. 4). Aggregation changes interpretation. Curated participant subset and all contributors differ; reported 2.5 versus 2.8 hours requires reconciliation. English technical evaluation cannot demonstrate all-language performance.

### PAPER_06: ClearFlow: Deep Learning-Based Fluency Enhancer for Stuttered Speech

Survey reference [7]; P019; ClearFlow. [Saved analysis](../02-literature/analysis/01_INDIVIDUAL_PAPER_SUMMARIES/PAPER_06_ANALYSIS.md); [verified DOI](https://doi.org/10.1109/COSMIC67569.2025.11380940).

CNN-BiLSTM 89.2% accuracy (p. 4) is author-reported on its own protocol. Preliminary pre-recorded feedback averages 85 ms (p. 5); configured DAF delay is 200 ms and pitch change +/-10%, not the same timing endpoint. SpeechAI does not implement DAF/AAF or reproduce this classifier.

### PAPER_07: Deep Analysis of MFCC, LPC, MEL Spectrogram, and Weighted Features to Classify Stuttered and Non-Stuttered Speech

Survey reference [8]; P019, T04; weighted acoustic features. [Saved analysis](../02-literature/analysis/01_INDIVIDUAL_PAPER_SUMMARIES/PAPER_07_ANALYSIS.md); [verified DOI](https://doi.org/10.1109/ICERECT65215.2025.11376013).

The 92% CNN-WMFCC and 90% CNN-MFCC values belong to Table I (p. 3). Tables say validation accuracy while giving test counts; preserve that ambiguity. Random augmented chunks may not be speaker-independent. SpeechAI has no explicit weighted MFCC/LPC classifier.

### PAPER_08: DEMO: EaseTalk: An LLM-Driven Speech Practice Tool for Real-Life Scenarios

Survey reference [13]; P023; EaseTalk. [Saved analysis](../02-literature/analysis/01_INDIVIDUAL_PAPER_SUMMARIES/PAPER_08_ANALYSIS.md); [verified DOI](https://doi.org/10.1109/SMARTCOMP65954.2025.00045).

Everyday-conversation role play with ASR and prompted GPT3.5 is a direct counterexample to the claim that tools only cover educational/work settings. Formal testing with people who stutter had not occurred (p. 2). Participation/avoidance and voluntary stuttering offer alternative outcomes to maximizing fluency scores.

### PAPER_09: Dysfluency Classification in Stuttered Speech Using Deep Learning for Real-Time Applications

Survey reference [5]; P019, T04; Jouaiti/Dautenhahn. [Saved analysis](../02-literature/analysis/01_INDIVIDUAL_PAPER_SUMMARIES/PAPER_09_ANALYSIS.md); [verified DOI](https://doi.org/10.1109/ICASSP43922.2022.9746638).

Correct the configuration: FluencyBank binary 88.3% accuracy is MFCC-only; MFCC plus phonemes is 82.1% (p. 3, Table 1). About 200 ms is an estimated processing total including feature extraction for a three-second clip; combined CPU inference alone is 30 ms (p. 4), not zero-lookahead end-to-end latency. The source accuracy equation is itself nonstandard.

### PAPER_10: Enhancing Communication Skills in Higher Education Through Artificial Intelligence and Virtual Reality

Survey reference [17]; P023; AI/VR training. [Saved analysis](../02-literature/analysis/01_INDIVIDUAL_PAPER_SUMMARIES/PAPER_10_ANALYSIS.md); [verified DOI](https://doi.org/10.1109/IFE63672.2025.11024614).

A small randomized study of eight students reports pace 66% to 82% and gaze 59% to 85% (p. 5). Small sample, synthetic score perturbation and unexplained statistical combinations limit inference. These are not SpeechAI effects. Use its human rubric only after adaptation and validation; preserve corrected author order.

### PAPER_11: Enhancing Real-Time Facial Emotion Detection with YOLOv12 Architecture

Survey reference [14]; P021, T04; YOLO facial expressions. [Saved analysis](../02-literature/analysis/01_INDIVIDUAL_PAPER_SUMMARIES/PAPER_11_ANALYSIS.md); [verified DOI](https://doi.org/10.1109/ICEEI68459.2025.11330266).

Headline 82.0% accuracy conflicts with Table II mAP50 and mAP50-95 both 0.82 (p. 4). Happy-class mAP ordering is anomalous. The stated 5,404-image subset is not the size of AffectNet as a whole. Do not silently relabel mAP as classification accuracy or equate expression with inner emotion.

### PAPER_12: Enhancing Stuttering Detection and Classification Using Wav2Vec2.0

Survey reference [9]; P019; Wav2Vec2 stutter classification. [Saved analysis](../02-literature/analysis/01_INDIVIDUAL_PAPER_SUMMARIES/PAPER_12_ANALYSIS.md); [verified DOI](https://doi.org/10.1109/AISP61711.2024.10870651).

Pretrained representations remain relevant, but UAR, total accuracy and gains vary by split/task. Table V (p. 5) has E-split UAR 60.88 to 63.59 and total accuracy 71.33 to 71.52; not all outcomes improve. SpeechAI regresses six proxy targets, so these classifier gains cannot benchmark its regression loss.

### PAPER_13: Gamified Conversational AI Tool for Improving Social and Emotional Skills in Children with Autism Spectrum Disorder

Survey reference [21]; P025; gamified ASD interaction. [Saved analysis](../02-literature/analysis/01_INDIVIDUAL_PAPER_SUMMARIES/PAPER_13_ANALYSIS.md); [verified DOI](https://doi.org/10.1109/ICIDCA66325.2025.11280424).

Stars, badges and dialogue support are product-design examples, not clinical outcomes. Approached 90% is qualitative prose (p. 6), with unclear cohort/model/task. No validated longitudinal engagement or ASD improvement can be inferred. SpeechAI is not an ASD-specific caregiver/child intervention.

### PAPER_14: Improve Communication Skills using AI

Survey reference [16]; P021, T04; voice/face coaching. [Saved analysis](../02-literature/analysis/01_INDIVIDUAL_PAPER_SUMMARIES/PAPER_14_ANALYSIS.md); [verified DOI](https://doi.org/10.1109/ESCI56872.2023.10099941).

Voice 90.68% is validation accuracy in prose but test accuracy in Table I (p. 4); preserve disagreement. Face 67.37% is explicitly present in Table II on the same page and is NOT unsupported simply because the saved curated result list omitted it. Comparison conditions and improvement outcomes remain weakly established.

### PAPER_15: Phoneme based Kannada Speech Corpus for Automatic Speech Recognition System

Survey reference [1]; P017; Kannada corpus. [Saved analysis](../02-literature/analysis/01_INDIVIDUAL_PAPER_SUMMARIES/PAPER_15_ANALYSIS.md); [verified DOI](https://doi.org/10.1109/ICDCECE53908.2022.9793010).

Retain as language-specific corpus collection and encoding work, not a validated acoustic recognizer. Corpus size, speaker coverage and WER/accuracy are not reported in the inspected paper. Script-to-code mapping does not establish acoustic phoneme alignment. SpeechAI has no Kannada runtime model.

### PAPER_16: Real Time Analysis and Recognition of Facial Expressions

Survey reference [15]; P021; expression feedback. [Saved analysis](../02-literature/analysis/01_INDIVIDUAL_PAPER_SUMMARIES/PAPER_16_ANALYSIS.md); [verified DOI](https://doi.org/10.1109/HSWTech64936.2025.11277426).

Treat as a training-stage prototype. Preliminary CNN accuracy is approximately 49% after 16 epochs (p. 5); webcam real-time integration also appears as future work (p. 6). Title and architecture are not evidence of final deployed FER performance. SpeechAI landmark geometry is a different task.

### PAPER_17: Simplifying Techniques For Speech Therapy With Cutting-Edge Application

Survey reference [22]; P025; broad therapy app. [Saved analysis](../02-literature/analysis/01_INDIVIDUAL_PAPER_SUMMARIES/PAPER_17_ANALYSIS.md); [verified DOI](https://doi.org/10.1109/ICAECA63854.2025.11012593).

Author-reported 89.6-94.2% values and 1.5-2.0 seconds (p. 5) lack reproducible named data/cohort/clinical protocol. Zero-latency wording conflicts with those times. Preserve conceptual exercise/history comparison; do not adopt diagnostic scope or make a numerical cross-system ranking.

### PAPER_18: Smart Prep: AI Based Interactive Interview Preparation System

Survey reference [18]; P023; Smart Prep. [Saved analysis](../02-literature/analysis/01_INDIVIDUAL_PAPER_SUMMARIES/PAPER_18_ANALYSIS.md); [verified DOI](https://doi.org/10.1109/OTCON65728.2025.11070972).

Useful external-API coaching comparator: Svelte/Flask/ChatGPT, agents and interview feedback. Positive survey percentages lack user denominator; illustrative 60 to 75 to 85% progress is not a controlled gain. Reported 3/5-second question response and 1.5-second switching (p. 5) lack full hardware/network protocol. Not a stutter-event baseline.

### PAPER_19: SpeechMirror: A Multimodal Visual Analytics System for Personalized Reflection of Online Public Speaking Effectiveness

Survey reference [20]; P021, T04; SpeechMirror. [Saved analysis](../02-literature/analysis/01_INDIVIDUAL_PAPER_SUMMARIES/PAPER_19_ANALYSIS.md); [verified DOI](https://doi.org/10.1109/TVCG.2023.3326932).

Strong multimodal prior art: linked visual analytics, reference retrieval, 102 contest videos and eight evaluation participants, distinct from six formative interviewees. P. 8 describes 6.01/7 with the label usability while discussing usefulness; retain exact construct wording and small-sample context rather than declaring a universal usefulness score. Factor associations and usability do not show therapy efficacy.

### PAPER_20: StutterAI: Virtual Assistant for Stutter Detection and Analysis Through Machine Learning and Natural Language Processing Approaches

Survey reference [12]; P019; StutterAI. [Saved analysis](../02-literature/analysis/01_INDIVIDUAL_PAPER_SUMMARIES/PAPER_20_ANALYSIS.md); [verified DOI](https://doi.org/10.1109/ICAC60630.2023.10417150).

Integrated detection, severity/exercise/profile workflow weakens the claim that earlier work lacks a feedback loop. Table IV (p. 6) reports modest accuracy: repetition 0.48, prolongation 0.54, blocks 0.55 and status 0.63. Data/model roles and clinical SSI equivalence need clarification. Architecture scope is not demonstrated efficacy.

### PAPER_21: StutterNet: Stuttering Disfluencies Detection in Synthetic Speech Signals via Mel Frequency Cepstral Coefficients Features Using Deep Learning

Survey reference [6]; P019, T04; MFCC StutterNet. [Saved analysis](../02-literature/analysis/01_INDIVIDUAL_PAPER_SUMMARIES/PAPER_21_ANALYSIS.md); [verified DOI](https://doi.org/10.1109/ACCESS.2024.3429343).

93.84% is epoch-50 validation accuracy, alongside 96.02% training accuracy (p. 10), not a standalone held-out system result. Other reported results (92.85% tenfold; dataset scores 93.36/87.18) have different meanings. Nonstandard formulas and F1/recall units remain unresolved; do not silently repair them or conflate other StutterNet architectures.

### PAPER_22: The Detection of Dysarthria Severity Levels Using AI Models: A Review

Survey reference [26]; P027; dysarthria review. [Saved analysis](../02-literature/analysis/01_INDIVIDUAL_PAPER_SUMMARIES/PAPER_22_ANALYSIS.md); [verified DOI](https://doi.org/10.1109/ACCESS.2024.3382574).

44 included articles and heterogeneous audio/image accuracy ranges (p. 11) support a need for consistent clinical targets and protocols. The ranges cannot show that image models outperform audio models. SpeechAI confidence/clarity or repetition proxies are not validated dysarthria severity.

### PAPER_23: Virtual Communication Partner for English Learning Based on Speech Recognition

Survey reference [3]; P017; English communication partner. [Saved analysis](../02-literature/analysis/01_INDIVIDUAL_PAPER_SUMMARIES/PAPER_23_ANALYSIS.md); [verified DOI](https://doi.org/10.1109/ECEI60433.2024.10510812).

A broader ASR/dialogue/TTS/learning platform, not just recognition. Claimed recognition/entity/intent accuracy of at least 90%/85%/80% (p. 2) lacks transparent benchmark denominators; no reliable numerical intervention effect is recoverable. Useful system comparator but not a source for SpeechAI grammar/vocabulary implementation.

## Cross-cutting changes required in the literature review

| Old survey tendency | What the 23-paper evidence adds | Revision |
|---|---|---|
| Integration itself presented as the main gap | SpeechMirror, StutterAI, Mal-assist, EaseTalk and virtual partners already integrate multiple functions | Compare concrete outputs, evaluated contexts, reliability and missingness handling rather than claim first integration. |
| Strong headline percentages listed together | Accuracy, mAP, WER, UAR, validation curves, satisfaction and usability have different units and denominators | Keep task-specific groups and protocol columns; do not produce a single ranked leaderboard. |
| Real-time labels accepted at face value | Three-second observation windows, isolated inference timings, pre-recorded tests and future webcam work differ | State observation context, buffering, preprocessing, hardware and endpoint timestamps separately. |
| Clinical/learning benefit implied by application design | Many studies have no formal trial, unclear cohorts, weak controls or small samples | Separate detector correctness, feedback usefulness, usability and longitudinal efficacy. |
| Generic language/culture gap | Boli aggregation, Kannada resource work, Malayalam WER and GNN task uncertainty show specific transfer problems | Define language, accent, speaking task and speaker-disjoint evaluation; do not assume multilingual applicability. |
| Emotional score treated as a communication-quality dimension | Expression classifiers and landmark geometry are different constructs; even trained FER studies have metric issues | Evaluate observable behavior; do not infer psychological state or appropriateness from a fixed output. |
| Single score assumed interpretable | SpeechMirror factor associations and heterogeneous rubrics question universal weighting | Calibrate against a defined human rubric and report components, uncertainty and missingness. |

## What is missing despite complete identity overlap

All 23 are cited, but adequate critical coverage is missing for speaker/augmentation leakage, label provenance, class imbalance, alternative participation-centered goals, event versus transcript metrics, API model nonstationarity, visual construct validity, timing boundaries and the weakness of clinical outcome evidence. These omissions matter more than reference count.

The supplied 23-paper selection is a bounded corpus. Exhaustiveness of the global literature, a documented search strategy, database coverage, inclusion/exclusion criteria, screening agreement and the absence of relevant newer work are **NOT VERIFIED**. This report does not claim a systematic review or establish novelty. A reproducible search update would be future research work, distinct from repeating the already completed identity checks.

## Recommended literature structure for the new paper

Use five linked strands: (1) ASR and speaker/language robustness, (2) acoustic/event assessment, (3) practice and feedback applications, (4) multimodal observable-behavior analytics, and (5) evaluation/clinical validity. For each, state its relevance to an actually implemented SpeechAI component and the precise unanswered question. Keep foundational model citations separate from application outcome studies and secondary reviews. Preserve all unresolved discrepancy notes in the existing audit rather than smoothing them into apparently consistent results.
