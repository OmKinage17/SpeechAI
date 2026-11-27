> Literature analysis, 12 November 2026. Citations use 1-based local PDF pages. Literature results are author-reported and not independently reproduced. This is not the final Springer manuscript.

# Detailed literature survey

## Review design and evidence boundaries

This is a critical review of the 23 supplied PDFs, covering 170 local pages. It is not an independently comprehensive or PRISMA-compliant search of the field. The original selection strategy and excluded publications are unknown. Saved page-level extraction, 23 individual analyses, the master matrix and Crossref records provide traceability; unresolved visual and metadata issues remain explicit.

The collection includes prediction experiments, dataset contributions, demos, integrated prototypes, usability/design studies, educational interventions and two clinical reviews. These evidence classes answer different questions. Prediction accuracy does not establish learning benefit, a usable interface does not validate a clinical measure, and a review does not supply a new benchmark.

## 1. Stuttering data, representations and detection

Boli connects multilingual data, participant experience and external evaluation. It provides annotated read/spontaneous speech and tests English Boli after training on SEP-28k. Its pooled and speaker-wise WER results differ substantially (PAPER_05, pp. 2-4). SpeechAI's heterogeneous proxy-label construction is not validated by sharing those corpus names.

Several papers support acoustic baselines. PAPER_09 (pp. 2-4) combines MFCC and phonological features with BiLSTM branches and reports feature/inference timing. PAPER_07 (pp. 2-4) compares spectral and derivative features under CNN/BiLSTM. PAPER_06 (pp. 3-5) couples CNN-BiLSTM with preliminary auditory feedback. Their labels, splits and timing boundaries differ, so their accuracies cannot form a common ranking.

PAPER_12 (pp. 2-5) is the closest pretrained-representation precedent: Wav2Vec2 layers/variants, classifier heads, fine-tuning and binary-to-multiclass gating. It explicitly considers speaker-dominated podcast partitions and external FluencyBank testing. Its gains depend on the split and metric. SpeechAI instead uses attention pooling, six regression outputs and random row validation; the shared backbone does not establish comparable outcomes.

StutterAI integrates types, severity, exercises and profiles but reports modest detector values (PAPER_20, pp. 4-6). PAPER_21 (pp. 5-10) adds MFCC/SMOTE comparisons but has inconsistent endpoint definitions, units and counts. Its StutterNet name must be qualified by title/DOI rather than conflated with other architectures called StutterNet.

## 2. Pronunciation, language learning and assistive communication

PAPER_02 (pp. 3-5) uses vowel formants, temporal modeling and visual articulatory guidance. That acoustic task differs from SpeechAI's target/transcript WER and word mismatch highlighting. The reported learner study needs exact outcomes and design verification before causal claims.

PAPER_01 (pp. 3-6) integrates Malayalam Whisper-small adaptation, a FER CNN, mBART, transliteration and TTS. Its reported 53% WER and uneven expression F1 demonstrate why an integrated interface cannot be assumed accurate. PAPER_15 (pp. 3-4) contributes Kannada collection/encoding rather than a new predictive benchmark. PAPER_23 (pp. 2-3) describes broad English learning and school-system integration but incompletely specifies recognition and educational endpoints.

The cultural graph framework in PAPER_03 (pp. 3-5) raises context as a design concern. Its reported classification percentage does not establish intercultural competence when graph labels, task definitions and same-task baselines remain unclear. It provides no evidence that SpeechAI's pace/gaze thresholds generalize across cultures.

## 3. Feedback safety, scenarios and engagement

EaseTalk emphasizes realistic practice, participation and voluntary stuttering, and deliberately excludes AI therapeutic advice pending safer validation (PAPER_08, pp. 1-3). Its expert impressions are not a formal study with people who stutter. The distinction matters for SpeechAI's fluency scores and AI pathologist-style feedback: fewer events need not mean greater participation.

Smart Prep reports API-based interview agents, user feedback and response times, but undefined denominators and illustrative progress scores limit effectiveness inference (PAPER_18, pp. 3-6). The ASD gamified tool demonstrates profiles, scenarios and rewards without a reproducible model/cohort study (PAPER_13, pp. 3-6). Neither paper validates SpeechAI's rewards or streaks as therapeutic mechanisms.

The AI/VR study supplies a control-group/rubric design, but only eight learners and explicit noise addition to outcome scores (PAPER_10, pp. 2, 5-6). Large test statistics need raw participant data and analysis verification. Descriptive improvements must not become an assumed SpeechAI effect size.

## 4. Vision and multimodal reflection

SpeechMirror offers the richest multimodal comparator: 102 contest videos, feature extraction, factor analysis, reference retrieval and linked visualization, with separate formative and evaluation groups (PAPER_19, pp. 3-9). It also reports complexity, model errors and uncertainty needs. Its corpus-specific nonsignificant gaze/pace associations qualify universal weighting claims; they do not show those behaviors are always irrelevant.

Papers 11, 14 and 16 describe trained facial/voice classifiers (PAPER_11, pp. 2-5; PAPER_14, pp. 2-4; PAPER_16, pp. 4-6). SpeechAI's fixed emotion distribution is a missing measurement, not an evaluated alternative. Conflicting mAP/accuracy labels and training/test descriptions require source-level reconciliation. Observed expressions must also remain distinct from inferred psychological states.

## 5. Clinical validity and translation

The broad 231-study review and the 44-study dysarthria review emphasize diversity, standardized targets, interpretability and real-world validation (PAPER_04, pp. 7, 14-19; PAPER_22, pp. 2, 11-12). Their study-level accuracy ranges are heterogeneous secondary evidence. They do not validate SpeechAI's pseudo-WER, logprob clarity or mastery composite.

PAPER_17 (p. 5) illustrates the need to qualify high diagnostic percentages when data and clinical protocols are unclear. Its zero-latency language also conflicts with seconds-per-input figures. It remains an architectural comparator rather than a substitute for missing SpeechAI clinical evidence.

## Paper-by-paper evidence capsules

The following capsules ensure every supplied source remains represented in the survey. Full extraction and field-level caveats are in individual analyses.

### PAPER_01: AI-Based Communication Interface for Special Needs Children

**Task/evidence:** Integrated prototype with reported model and usability results. Language-specific communication and articulation support for Malayalam-speaking children with special needs (pp. 1-2).

**Approach and data:** Fine-tune openai/whisper-small on Malayalam Shrutilipi; combine a seven-class CNN facial-expression classifier, emotion-conditioned mBART-50 chatbot, rule-based Manglish transliteration, articulation text matching and TTS (pp. 3-5). ai4bharat/Shrutilipi for Malayalam ASR; FER facial-expression data; custom emotion-conditioned CSV with seven responses per question. ASR fine-tuning uses 1,000 Malayalam sentences (pp. 3, 5-6). Emotion/chat dataset counts and participant denominator are NOT REPORTED in the results prose.

**Critical assessment:** Reviewer interpretation: high WER undermines precise articulation feedback; undefined usability denominator, split details and outcome rubric limit reproducibility and clinical inference. Facial expressions should not be treated as direct emotional-state ground truth.

**SpeechAI connection:** Shares Whisper, text-based articulation feedback, exercises and multimodal UI. SpeechAI uses pretrained Whisper base without verified Malayalam adaptation, MediaPipe geometry and fixed emotion outputs; it does not implement mBART or a trained FER CNN. See [PAPER_01 full analysis](01_INDIVIDUAL_PAPER_SUMMARIES/PAPER_01_ANALYSIS.md).

### PAPER_02: AI-Based English Vowel Formant Recognition and Pronunciation Correction Platform

**Task/evidence:** Formant-based prototype with reported learner study. Aggregate ASR scores do not explain vowel-specific articulatory deviations (pp. 1-3).

**Approach and data:** CNN plus BiLSTM classifies vowel formant sequences; F1/F2/F3 comparison generates articulatory guidance and IPA/3D vowel-space visualizations (pp. 3-5). LibriSpeech train-clean-100 named for training; Santa Barbara Corpus/SLR155 named for testing; 62 learners in a three-week study (pp. 3-5). Actual selected audio count and learner control assignment NOT REPORTED.

**Critical assessment:** Reviewer: architecture, splits, acoustic segmentation ground truth, accent normalization and numerical learner endpoints are incompletely specified. Formant-to-articulator mappings are approximations, not measured tongue movement.

**SpeechAI connection:** Directly distinguishes phonetic scoring from SpeechAI jiwer/SequenceMatcher text agreement. SpeechAI has no Parselmouth formant/DTW vowel module. See [PAPER_02 full analysis](01_INDIVIDUAL_PAPER_SUMMARIES/PAPER_02_ANALYSIS.md).

### PAPER_03: AI-Driven Cross-Cultural Communication Enhancer for English Learners: Bridging Language and Cultural Understanding

**Task/evidence:** GNN framework with reported classification results. Model relationships between linguistic expressions and cultural context to guide English learners (pp. 1-3).

**Approach and data:** Graph nodes represent words/phrases/cultural references and edges their relationships; GNN contextualizes recommendations and scenario practice (p. 3). Kaggle Speech Accent Archive cited. Selected sample count, cultural annotation protocol, graph statistics and label definitions NOT REPORTED (p. 3).

**Critical assessment:** Reviewer: task/labels, graph construction and comparable baselines unclear. Table I DT/RF/GBC/SVM values cite reference [5], a movie-review classification paper, so a same-task comparison is not established. Local PDF has five pages while Crossref lists 1-6.

**SpeechAI connection:** Supports questioning universal pace/gaze thresholds; SpeechAI implements no GNN or cultural annotation/inference. See [PAPER_03 full analysis](01_INDIVIDUAL_PAPER_SUMMARIES/PAPER_03_ANALYSIS.md).

### PAPER_04: Artificial Intelligence for Speech Classification and Enhancement of Speech and Language Disorders: Techniques, Applications, and Future Directions

**Task/evidence:** Systematic literature review; secondary evidence. Fragmented evidence across disorders, datasets, features and deployment prevents generalizable clinical translation (pp. 1-7).

**Approach and data:** PRISMA-style search/screening of Scopus, Web of Science and PubMed; taxonomy spanning 16 disorders, traditional ML, deep/hybrid/multimodal models and enhancement (pp. 6-18). 2,360 identified records; 2,324 after deduplication; 295 full-text candidates; 14 unavailable; 281 read; 50 excluded; 231 included from 2007-2024 (p. 7).

**Critical assessment:** Secondary evidence; no pooled causal superiority or single benchmark. English/journal restrictions and unavailable papers limit coverage; cited primary studies and missing supplements need checking before numerical reuse.

**SpeechAI connection:** Directly supports evaluating SpeechAI proxy constructs, domain generalization, data provenance and clinical limitations. Does not validate SpeechAI formulas or hard-coded emotion. See [PAPER_04 full analysis](01_INDIVIDUAL_PAPER_SUMMARIES/PAPER_04_ANALYSIS.md).

### PAPER_05: Boli: A dataset for understanding stuttering experience and analyzing stuttered speech

**Task/evidence:** Dataset contribution with technical validation. Need word/timestamp annotations, multilingual Indian data and participant experiences beyond imbalanced existing corpora (pp. 1-3).

**Approach and data:** Crowdsourced demographic/questionnaire data, Rainbow Passage reading and image-description speech; manual word/timestamp labels for five stutter types; train on SEP-28k, test English Boli using MFCC classifiers and assess ASR (pp. 1-4). 67 participants collected; 28 retained with observed stutter (25 male/3 female); English plus Hindi(22), Telugu(2), Bengali(2), Marathi(1), Assamese(1). Table II gives 2.5 hours, text p. 3 says about 2.8 hours; resolve versions before reuse. Five event totals 140 SR,70 block,41 prolongation,21 WR,8 interjection (pp. 2-3).

**Critical assessment:** Small curated subset and uneven languages/gender; 2.5-vs-2.8-hour discrepancy; model versions and rater-reliability details require checking. English technical evaluation is not evidence for all listed languages.

**SpeechAI connection:** Strong candidate external evaluation for SpeechAI English/Indian-accent speech, provided access/license/label alignment are verified. SpeechAI corpus mapping currently uses proxy counts and has no Boli evaluation. See [PAPER_05 full analysis](01_INDIVIDUAL_PAPER_SUMMARIES/PAPER_05_ANALYSIS.md).

### PAPER_06: ClearFlow: Deep Learning-Based Fluency Enhancer for Stuttered Speech

**Task/evidence:** CNN-BiLSTM experiment and preliminary feedback prototype. Accessible timely detection of repetitions, prolongations and blocks with corrective feedback (pp. 1-3).

**Approach and data:** MFCC CNN-BiLSTM classifier; visual feedback, delayed auditory feedback (DAF) and altered auditory feedback (AAF) (pp. 3-5). Table I lists 860 UCLASS/FluencyBank samples: UCLASS repetitions120/prolongations90; FluencyBank repetitions300/prolongations200/blocks150. These are selected counts, not complete corpus sizes (p. 3).

**Critical assessment:** Small data and unclear speaker isolation; reproduction artifacts not supplied; DAF delay must not be confused with response latency or end-to-end clinical effectiveness.

**SpeechAI connection:** SpeechAI is batch coaching without DAF/AAF and uses regression/proxies rather than this event classifier. See [PAPER_06 full analysis](01_INDIVIDUAL_PAPER_SUMMARIES/PAPER_06_ANALYSIS.md).

### PAPER_07: Deep Analysis of MFCC, LPC, MEL Spectrogram, and Weighted Features to Classify Stuttered and Non-Stuttered Speech

**Task/evidence:** CNN/BiLSTM feature comparison. Identify fluent versus stuttered speech with informative acoustic/derivative features (pp. 1-2).

**Approach and data:** Compare CNN and BiLSTM with MFCC/LPC/Mel and weighted first/second derivative combinations WMFCC/WLPC/WMEL (pp. 2-4). 37 UCLASS Release One recordings from 4 female/33 male participants; augmented to 2,597 three-second items;520 test items reported (pp. 2-4).

**Critical assessment:** Random augmented-chunk partitioning may leak speaker or augmentation relatives; task is binary despite an architecture description mentioning eight labels. Weighted feature formulas and validation/test semantics need replication.

**SpeechAI connection:** Motivates acoustic baselines for SpeechAI; SpeechAI has no explicit MFCC/LPC feature classifier. See [PAPER_07 full analysis](01_INDIVIDUAL_PAPER_SUMMARIES/PAPER_07_ANALYSIS.md).

### PAPER_08: DEMO: EaseTalk: An LLM-Driven Speech Practice Tool for Real-Life Scenarios

**Task/evidence:** Three-page demo; preliminary expert impressions. Transfer practice to everyday conversations and reduce avoidance without making fluency the sole goal (pp. 1-3).

**Approach and data:** Flutter/Firebase scenario-based role play; ASR text and prompt-engineered GPT3.5 support conversation and purported disfluency identification; voluntary stuttering allowed (pp. 1-2). No formal participant dataset or benchmark. Domain-expert feedback described; exact expert sample size NOT REPORTED (pp. 2-3).

**Critical assessment:** No formal user trial, detection metrics or acoustic validation; transcript prompts cannot guarantee detection of silent blocks/prolongations. Expert enthusiasm is not efficacy evidence.

**SpeechAI connection:** Closest conceptual comparison for SpeechAI generated exercises/advice. SpeechAI currently returns AI pathologist-style advice and numerical fluency scores; it lacks the same explicit feedback-safety design evidence. See [PAPER_08 full analysis](01_INDIVIDUAL_PAPER_SUMMARIES/PAPER_08_ANALYSIS.md).

### PAPER_09: Dysfluency Classification in Stuttered Speech Using Deep Learning for Real-Time Applications

**Task/evidence:** Primary BiLSTM feature and runtime experiment. Combine temporal/acoustic evidence with low false-positive rate and measurable inference cost (pp. 1-3).

**Approach and data:** BiLSTM branches for MFCC, phonological posterior features and encoded phoneme strings; concatenate dense outputs for binary or five-class prediction (pp. 2-3). 25 annotated UCLASS recordings used;4,144 annotated FluencyBank clips and 28,177 SEP-28K clips before unsure filtering. Block class excluded to align annotations (p. 2).

**Critical assessment:** Clip-random CV/mixture testing is not speaker-independent external validation; accuracy formula and some table/prose F1 values conflict. BiLSTM and three-second windows are not zero-lookahead streaming.

**SpeechAI connection:** Useful acoustic detector and latency baseline; SpeechAI currently rule-detects events and lacks equivalent measured latency. See [PAPER_09 full analysis](01_INDIVIDUAL_PAPER_SUMMARIES/PAPER_09_ANALYSIS.md).

### PAPER_10: Enhancing Communication Skills in Higher Education Through Artificial Intelligence and Virtual Reality

**Task/evidence:** Small controlled pre/post study with noise-adjusted scores. Evaluate communication-skills practice with immersive feedback rather than traditional training (pp. 1-3).

**Approach and data:** Eight students randomized between control and Meta Quest3/Virtual Speech conditions; two professors score pace, gaze, listenability, fillers, content, body language; surveys and t-tests (pp. 2-6). Eight students, four per arm apparent from survey counts; single campus; rubric0-100. Participant-level raw scores, randomization sequence and longitudinal follow-up NOT REPORTED (pp. 2-6).

**Critical assessment:** Reviewer: n=8 limits inference; synthetic outcome perturbation and unexplained t/p combinations weaken causal/statistical credibility. Do not transfer reported significance into a SpeechAI efficacy claim.

**SpeechAI connection:** Offers a candidate human-rating rubric for SpeechAI video, not a compatible classifier benchmark; SpeechAI has no VR intervention or controlled outcome study. See [PAPER_10 full analysis](01_INDIVIDUAL_PAPER_SUMMARIES/PAPER_10_ANALYSIS.md).

### PAPER_11: Enhancing Real-Time Facial Emotion Detection with YOLOv12 Architecture

**Task/evidence:** YOLOv12n transfer-learning experiment. Balance facial-expression recognition and inference efficiency under lighting/occlusion (pp. 1-2).

**Approach and data:** Fine-tune pretrained YOLOv12n with area attention, R-ELAN and depthwise convolutions for eight expression categories (p. 2). AffectNet-derived Kaggle YOLO subset. Full AffectNet around 0.4million described, but Table II evaluates5,404 images across eight classes; these are distinct counts (pp. 2,4).

**Critical assessment:** Reviewer: comparison table cites other architectures without establishing matched training/test settings; metric naming, confidence percentages and mAP ordering are inconsistent. A box confidence is not a psychological-state probability.

**SpeechAI connection:** Potential replacement candidate for SpeechAI fixed emotion outputs, but not an implemented module; landmark facing differs from expression classification. See [PAPER_11 full analysis](01_INDIVIDUAL_PAPER_SUMMARIES/PAPER_11_ANALYSIS.md).

### PAPER_12: Enhancing Stuttering Detection and Classification Using Wav2Vec2.0

**Task/evidence:** Wav2Vec2 classification, splits and two-stage ablations. Limited/imbalanced stuttering labels and speaker-dominated podcast partitions (pp. 1-2).

**Approach and data:** Mean temporal Wav2Vec2 embeddings with SVM/CNN/transformer; fine-tune base/large variants; compare one-stage with binary then multiclass detection (pp. 2-5). Around 28,000 SEP-28k clips annotated by three raters;4,144 FluencyBank clips described; class distributions differ by E/T/D splits (p. 2).

**Critical assessment:** Reviewer: ambiguous-sample removal affects coverage; classifier task differs from regression; gains depend on split/metric. Not all referenced baselines share the same partition protocol.

**SpeechAI connection:** Most direct pretrained-backbone precedent; SpeechAI also adapts Wav2Vec2 but predicts six mixed proxy targets via attention pooling and uses random row validation. See [PAPER_12 full analysis](01_INDIVIDUAL_PAPER_SUMMARIES/PAPER_12_ANALYSIS.md).

### PAPER_13: Gamified Conversational AI Tool for Improving Social and Emotional Skills in Children with Autism Spectrum Disorder

**Task/evidence:** Prototype/interface demonstrations with small classification illustration. Accessible personalized scenario practice and engagement for social/emotional communication (pp. 1-3).

**Approach and data:** Authenticated child/caregiver profiles, scenario selection, rule/AI-guided dialogue, positive reinforcement, stars/badges/levels and progress tracking (pp. 3-5). No named training corpus, train/test item counts, participant cohort size or clinical recruitment protocol established in reviewed text. Figure10 illustrates emotion/greeting/request intent classes (p. 5).

**Critical assessment:** Reviewer: unspecified data/model/trial makes claims of reliable understanding and sustained engagement unsubstantiated. No inferable clinical efficacy. Extracted dashboard image visibly shows zero completed scenarios/zero success in one example; do not treat it as outcome data.

**SpeechAI connection:** Shares rewards/streaks/exercises with SpeechAI; SpeechAI does not implement ASD-specific scenarios, caregiver roles or validated child outcomes. See [PAPER_13 full analysis](01_INDIVIDUAL_PAPER_SUMMARIES/PAPER_13_ANALYSIS.md).

### PAPER_14: Improve Communication Skills using AI

**Task/evidence:** CNN/LSTM prototype and reported learning curves. Provide public-speaking/interview practice with voice, face and language feedback (pp. 1-3).

**Approach and data:** Pipe/filter web architecture with CNN facial expressions, LSTM voice emotion and intended NLP grammar/vocabulary guidance (pp. 2-3). FER2013 for face and TESS for voice; selected training/validation counts and speaker-independent partition NOT REPORTED (p. 2).

**Critical assessment:** Reviewer: speaker leakage risk in small acted-emotion corpus; model/reporting inconsistency; no validated communication-improvement study or well-specified grammar module.

**SpeechAI connection:** Similar audiovisual coaching intent; SpeechAI fixed emotion distribution is not equivalent to trained CNN/LSTM emotion recognition. See [PAPER_14 full analysis](01_INDIVIDUAL_PAPER_SUMMARIES/PAPER_14_ANALYSIS.md).

### PAPER_15: Phoneme based Kannada Speech Corpus for Automatic Speech Recognition System

**Task/evidence:** Dataset/encoding method; no predictive benchmark. Lack of standardized Kannada speech resources with text/phonetic/numeric representations (pp. 1-3).

**Approach and data:** Website scrapes unique Kannada words using script regex; algorithms map characters, diacritics and consonants into phonetic/numeric codes; users record selected words (pp. 2-4). An actively growing crowdsourced Kannada corpus; final speaker/recording/hour counts NOT REPORTED (pp. 3-4). Literature counts on p. 1 refer to other datasets.

**Critical assessment:** Reviewer: unknown corpus size, licenses, annotation QA and speaker coverage; storing names/demographics needs governance. Script encoding is not validated acoustic phoneme alignment.

**SpeechAI connection:** Useful future data-collection lessons; SpeechAI is English-configured and has no Kannada model/corpus ingestion. See [PAPER_15 full analysis](01_INDIVIDUAL_PAPER_SUMMARIES/PAPER_15_ANALYSIS.md).

### PAPER_16: Real Time Analysis and Recognition of Facial Expressions

**Task/evidence:** CNN/ResNet50 training prototype. Provide feedback on visible expressions during presentations/interviews (pp. 1-3).

**Approach and data:** CNN and pretrained/residual ResNet50, face detection and webcam-oriented expression feedback (pp. 3-6). FER2013 described as 35,887grayscale faces; CK+593sequences; custom validation set described without size, identity split or release (pp. 4-5).

**Critical assessment:** Reviewer: incomplete final metric/test protocol and ambiguity between implemented/training-stage/future webcam functionality; custom validation sample size absent. Visible expression is not inner state.

**SpeechAI connection:** SpeechAI already has landmark video extraction but emotion is fixed; neither project is established as validated psychological interpretation. See [PAPER_16 full analysis](01_INDIVIDUAL_PAPER_SUMMARIES/PAPER_16_ANALYSIS.md).

### PAPER_17: Simplifying Techniques For Speech Therapy With Cutting-Edge Application

**Task/evidence:** CNN-BiLSTM system with reported accuracy/time table. Accessible automated speech assessment, therapy exercises and progress monitoring (pp. 1-3).

**Approach and data:** MFCC CNN-BiLSTM disorder classification and personalized/gamified therapy interfaces (pp. 3-5). No reproducibly identified named dataset, cohort/sample counts or clinical ground-truth protocol in the inspected methods/results (pp. 3-5).

**Critical assessment:** Reviewer: source claims zero latency while reporting1.5-2.0s; clinical categories/tasks/data undefined; app screenshots are not independent diagnostic validation.

**SpeechAI connection:** Similar practice/history architecture but SpeechAI has no validated apraxia/aphonia/dysarthria classifier. Must not borrow this paper diagnostic scope. See [PAPER_17 full analysis](01_INDIVIDUAL_PAPER_SUMMARIES/PAPER_17_ANALYSIS.md).

### PAPER_18: Smart Prep: AI Based Interactive Interview Preparation System

**Task/evidence:** Web application and survey/performance report. Flexible interview practice with domain-specific simulated interviewers and feedback (pp. 1-3).

**Approach and data:** Svelte frontend, Flask backend, OpenAI ChatGPT API with role-specific agents, voice-to-text option and session/thread handling (pp. 3-4). Participant backgrounds mentioned but exact user count, recruitment and raw survey/test data NOT REPORTED (p. 5).

**Critical assessment:** Reviewer: undefined cohort and rubric, external model nonstationarity and English-only scope; survey satisfaction is not clinical/fluency accuracy.

**SpeechAI connection:** Direct comparison for SpeechAI generated interview prompts and advice; SpeechAI is not a multi-agent interview dialogue system and uses different stack. See [PAPER_18 full analysis](01_INDIVIDUAL_PAPER_SUMMARIES/PAPER_18_ANALYSIS.md).

### PAPER_19: SpeechMirror: A Multimodal Visual Analytics System for Personalized Reflection of Online Public Speaking Effectiveness

**Task/evidence:** Design study, corpus analysis and usability evaluation. Help online speakers understand and compare presentation techniques using evidence from other speeches (pp. 1-4).

**Approach and data:** SpeechMirror integrates video/acoustic/text features, factor-effectiveness analysis, similarity recommendation, SpeechTwin visual summaries, SpeechPlayer overlays and linked panels (pp. 4-7). 102 WCPS speech videos, about 7 minutes each;6 formative interviewees(4 experts/2 amateurs) and separate 8 evaluation participants(4 experts/4 amateurs) (pp. 3-4,8).

**Critical assessment:** Reviewer:contest-rank correlations are not causal communication benefit; small usability group and high-quality contest domain limit generalization; feature extraction inaccuracies acknowledged. Crossref early-access metadata differs from final local 30(1),606-616,2024.

**SpeechAI connection:** Strongest multimodal architecture comparator; SpeechAI has rule windows/weighted scores but no reference-video retrieval, SpeechTwin, empirically fitted factor effects or validated expression inference. See [PAPER_19 full analysis](01_INDIVIDUAL_PAPER_SUMMARIES/PAPER_19_ANALYSIS.md).

### PAPER_20: StutterAI: Virtual Assistant for Stutter Detection and Analysis Through Machine Learning and Natural Language Processing Approaches

**Task/evidence:** Integrated CNN/NLP system with modest reported detector results. Detect stuttering type/location/severity and provide personalized practice (pp. 1,4-6).

**Approach and data:** Google Voice Recognition adaptation, MFCC/Tonnetz/Mel/Chroma, CNN models, transcript comparisons and Wav2Vec2-related word/syllable analysis; severity/exercise workflow (pp. 4-5). LibriStutter20 h source description, UCLASS128 speakers with 104 train/12 val/12 test reported, SEParound28k plus FluencyBankaround4k described; which corpus supports each reported result is not fully reconciled(pp. 4-6).

**Critical assessment:** Reviewer:corpus mixing/selected training details unclear; simple stutters/words ratio cannot be assumed equivalent to full clinical SSI-4; four-type-versus-three-results discrepancy. Upstream corpus figures must not be adopted without verifying source/version.

**SpeechAI connection:** Closest stutter-assistant comparison for SpeechAI exercise/report functions. SpeechAI proxy regression/rules do not implement these CNN/SSI clinical workflows. See [PAPER_20 full analysis](01_INDIVIDUAL_PAPER_SUMMARIES/PAPER_20_ANALYSIS.md).

### PAPER_21: StutterNet: Stuttering Disfluencies Detection in Synthetic Speech Signals via Mel Frequency Cepstral Coefficients Features Using Deep Learning

**Task/evidence:** StutterNet model comparison with major reporting ambiguities. Separate stuttered from normal speech under class imbalance (pp. 1,4-6).

**Approach and data:** 40 mean MFCC features, SMOTE balancing, RF/ETC/SVM/MLP/AdaBoost and BiLSTM/RNN/LSTM comparisons; proposed StutterNet diagram and hybrid description (pp. 4-10). UCLASS described as 456 records/138 speakers, with LibriStutter additional validation later. Title says synthetic signals but UCLASS is principal corpus; exact synthetic construction, selected split identity and SMOTE ordering are not adequately reconciled(pp. 5-10).

**Critical assessment:** Reviewer:reported F1 of 9.54%, recall0.82% versus82%, nonstandard TP equation, and frequency described as 229stutters/second require clarification(pp. 8-10). 93.36/87.18 scores and split/SMOTE provenance unclear. Do not repair metrics by guessing. This StutterNet is not automatically the same model as TDNN StutterNet cited by other papers.

**SpeechAI connection:** Useful caution against borrowing classifier percentages for SpeechAI; SpeechAI predicts heuristic targets and does not implement SMOTE/MFCC StutterNet. See [PAPER_21 full analysis](01_INDIVIDUAL_PAPER_SUMMARIES/PAPER_21_ANALYSIS.md).

### PAPER_22: The Detection of Dysarthria Severity Levels Using AI Models: A Review

**Task/evidence:** Systematic review; secondary study-level evidence. Assess valid severity/intelligibility features and AI techniques beyond subjective clinical variability(pp. 1-2).

**Approach and data:** Database/grey-literature search, screening and taxonomy of clinical vs ML severity assessment; compares audio, image, video and text features(pp. 2-11). 978identified publications,733after duplicates,44included severity/intelligibility articles; UA-Speech/TORGO and other condition corpora discussed; each has distinct patients/labels(pp. 2,6-10).

**Critical assessment:** Reviewer:heterogeneous corpora/features/labels prevent ranking; review percentages are secondary evidence; not a source for SpeechAI clinical ground truth.

**SpeechAI connection:** Clarifies why SpeechAI clarity/WER/repetition proxies do not constitute dysarthria severity or validated clinical assessment. See [PAPER_22 full analysis](01_INDIVIDUAL_PAPER_SUMMARIES/PAPER_22_ANALYSIS.md).

### PAPER_23: Virtual Communication Partner for English Learning Based on Speech Recognition

**Task/evidence:** ASR learning framework and class-level usage study. Integrate pronunciation, grammar, vocabulary, dialogue and progress support for non-specialist English learners(pp. 1-3).

**Approach and data:** ASR/acoustic and n-gram/deep language-model components, intent/entity analysis, context/dialogue management, TTS and school-platform integration(pp. 1-3). Two classes of 47 students each at F university in China; September-December2023usage study; experimental use averages35 min/day(p. 3). Training corpus and separate recognition-test size NOT REPORTED.

**Critical assessment:** Reviewer:proprietary/unspecified model details, nontransparent task denominators, class-level confounding and no reliable numerical intervention effect. References contain unusual unrelated/bibliographic text needing audit; do not copy their reference list wholesale.

**SpeechAI connection:** Shares practice, TTS/progress architecture; SpeechAI has no school-system integration or verified grammar/vocabulary inference. See [PAPER_23 full analysis](01_INDIVIDUAL_PAPER_SUMMARIES/PAPER_23_ANALYSIS.md).

## What the collection establishes

The collection supports grounded comparisons of acoustic classifiers, pretrained adaptation, visual analytics and practice systems. No reviewed experiment directly evaluates the current SpeechAI application. A defensible next step is an independent, task-matched evaluation of its implemented hybrid workflow with valid labels, explicit missingness and appropriately scoped advice. Novelty, superiority and clinical efficacy remain unestablished.
