> Bounded review of the 23 supplied PDFs. Page numbers are 1-based local PDF pages. Numerical results are author-reported, not independently reproduced or measured on SpeechAI.

# Datasets and evaluation metrics

## 1. Compare the evaluation task before comparing its score

The collection covers stutter presence/type classification, speech recognition, vowel classification, facial-expression detection, intent recognition, design/usability studies, educational interventions and secondary reviews. A percentage attached to one of these tasks is not a common measure of communication quality. Different speaker partitions, label definitions, corpora and averaging conventions can change a result even when the model name stays the same.

| Task / evidence class | Representative sources and pages | Appropriate endpoint | Comparison boundary |
|---|---|---|---|
| Binary stutter presence | PAPER_07 pp. 2-4; PAPER_09 pp. 2-4; PAPER_20 p. 6 | F1, sensitivity, specificity, balanced accuracy | Requires the same fluent/stutter policy, segment duration and independent speakers |
| Stutter type | PAPER_06 pp. 3-5; PAPER_12 pp. 2-5 | Per-class F1/recall, macro-F1, UAR | Block exclusion, ambiguous labels and multilabel handling differ |
| ASR transcription | PAPER_01 p. 6; PAPER_05 pp. 3-4 | Reference WER/CER with documented normalization | True reference-conditioned WER differs from SpeechAI's learned proxy target |
| Vowel pronunciation | PAPER_02 pp. 3-5 | Vowel-class F1, formant error, independent human ratings | Acoustic formants differ from recognized-word mismatch |
| Facial expressions | PAPER_11 pp. 2-5; PAPER_14 p. 4; PAPER_16 pp. 4-5 | Classification F1/accuracy or detection mAP, identity-held-out | Box localization mAP is not class accuracy; labels are not psychological ground truth |
| Dialogue/intent | PAPER_13 pp. 5-6; PAPER_18 pp. 3-5; PAPER_23 p. 2 | Labeled intent accuracy, blinded feedback quality | Product completion scores and survey satisfaction are separate endpoints |
| Reflection/usability | PAPER_08 pp. 2-3; PAPER_19 pp. 7-9 | Task success, qualitative themes, usability ratings | Expert opinions do not establish therapy effectiveness |
| Intervention | PAPER_02 p. 5; PAPER_10 pp. 2, 5-6; PAPER_23 p. 3 | Participant-level pre/post outcomes with a comparator | Randomization, independent observations, attrition and original scores matter |
| Review | PAPER_04 pp. 7-19; PAPER_22 pp. 2-12 | Study counts, taxonomies and documented gaps | Secondary accuracy ranges are not a new experiment or a pooled leaderboard |

## 2. Dataset and protocol inventory for every paper

Counts below preserve the selected subset, full source corpus, participant cohort and review-record distinctions. NOT REPORTED does not mean a dataset has no data; it means the required detail was not established from the reviewed supplied text.

| Paper | Dataset / cohort and page evidence | Protocol and unresolved details |
|---|---|---|
| [PAPER_01](01_INDIVIDUAL_PAPER_SUMMARIES/PAPER_01_ANALYSIS.md) | ai4bharat/Shrutilipi for Malayalam ASR; FER facial-expression data; custom emotion-conditioned CSV with seven responses per question. ASR fine-tuning uses 1,000 Malayalam sentences (pp. 3, 5-6). Emotion/chat dataset counts and participant denominator are NOT REPORTED in the results prose. | AdamW for Whisper; categorical cross-entropy/Adam for CNN; mBART Seq2SeqTrainer and three chatbot epochs. Exact held-out ASR split and speaker separation NOT REPORTED (pp. 3-6). |
| [PAPER_02](01_INDIVIDUAL_PAPER_SUMMARIES/PAPER_02_ANALYSIS.md) | LibriSpeech train-clean-100 named for training; Santa Barbara Corpus/SLR155 named for testing; 62 learners in a three-week study (pp. 3-5). Actual selected audio count and learner control assignment NOT REPORTED. | Keras CNN, batch normalization, max pooling, BiLSTM and softmax; stratified training/validation and cross-validation described without exact ratios, seeds or layer dimensions (p. 4). |
| [PAPER_03](01_INDIVIDUAL_PAPER_SUMMARIES/PAPER_03_ANALYSIS.md) | Kaggle Speech Accent Archive cited. Selected sample count, cultural annotation protocol, graph statistics and label definitions NOT REPORTED (p. 3). | Python execution and training/testing curves reported; GNN layer specification, split groups, seed and optimizer NOT REPORTED with reproducible detail (pp. 3-4). |
| [PAPER_04](01_INDIVIDUAL_PAPER_SUMMARIES/PAPER_04_ANALYSIS.md) | 2,360 identified records; 2,324 after deduplication; 295 full-text candidates; 14 unavailable; 281 read; 50 excluded; 231 included from 2007-2024 (p. 7). | No single new model training/test protocol; individual study protocols vary. Some detailed corpus/model tables are in supplementary material not supplied. |
| [PAPER_05](01_INDIVIDUAL_PAPER_SUMMARIES/PAPER_05_ANALYSIS.md) | 67 participants collected; 28 retained with observed stutter (25 male/3 female); English plus Hindi(22), Telugu(2), Bengali(2), Marathi(1), Assamese(1). Table II gives 2.5 hours, text p. 3 says about 2.8 hours; resolve versions before reuse. Five event totals 140 SR,70 block,41 prolongation,21 WR,8 interjection (pp. 2-3). | SEP-28k training and English-only Boli testing; balanced vs imbalanced source training. Exact hyperparameter/speaker grouping and balancing implementation need replication (pp. 3-4). |
| [PAPER_06](01_INDIVIDUAL_PAPER_SUMMARIES/PAPER_06_ANALYSIS.md) | Table I lists 860 UCLASS/FluencyBank samples: UCLASS repetitions120/prolongations90; FluencyBank repetitions300/prolongations200/blocks150. These are selected counts, not complete corpus sizes (p. 3). | 70/20/10 train/validation/test; 50 epochs, Adam LR .001, categorical cross-entropy and early stopping. Speaker grouping and split-before-augmentation are NOT REPORTED (p. 4). |
| [PAPER_07](01_INDIVIDUAL_PAPER_SUMMARIES/PAPER_07_ANALYSIS.md) | 37 UCLASS Release One recordings from 4 female/33 male participants; augmented to 2,597 three-second items;520 test items reported (pp. 2-4). | Random20% test;400 epochs; batch 32; CNN RMSprop LR .00005/dropout .1; four conv layers256/256/128/128 with kernel9; BiLSTM128/64 (pp. 2-3). |
| [PAPER_08](01_INDIVIDUAL_PAPER_SUMMARIES/PAPER_08_ANALYSIS.md) | No formal participant dataset or benchmark. Domain-expert feedback described; exact expert sample size NOT REPORTED (pp. 2-3). | No in-house training; OpenAI GPT3.5 inference. Fine-tuning, held-out test set and benchmark protocol NOT REPORTED. |
| [PAPER_09](01_INDIVIDUAL_PAPER_SUMMARIES/PAPER_09_ANALYSIS.md) | 25 annotated UCLASS recordings used;4,144 annotated FluencyBank clips and 28,177 SEP-28K clips before unsure filtering. Block class excluded to align annotations (p. 2). | Random clip10-fold CV; Adam1e-4, batch 32, dropout.5, early-stopping patience15; mixed-corpus experiments70/20/10 random. Binary custom loss1-(.85specificity+.15recall) (p. 3). |
| [PAPER_10](01_INDIVIDUAL_PAPER_SUMMARIES/PAPER_10_ANALYSIS.md) | Eight students, four per arm apparent from survey counts; single campus; rubric0-100. Participant-level raw scores, randomization sequence and longitudinal follow-up NOT REPORTED (pp. 2-6). | No project model training; education intervention pre/post with external platform. Duration/session dose requires full protocol clarification. |
| [PAPER_11](01_INDIVIDUAL_PAPER_SUMMARIES/PAPER_11_ANALYSIS.md) | AffectNet-derived Kaggle YOLO subset. Full AffectNet around 0.4million described, but Table II evaluates5,404 images across eight classes; these are distinct counts (pp. 2,4). | 20 epochs, SGD initialLR.001, cosine schedule, TeslaT4;2,569,608 parameters/272 layers;2.174 h training (p. 2). |
| [PAPER_12](01_INDIVIDUAL_PAPER_SUMMARIES/PAPER_12_ANALYSIS.md) | Around 28,000 SEP-28k clips annotated by three raters;4,144 FluencyBank clips described; class distributions differ by E/T/D splits (p. 2). | Transformer head 4 blocks/4 heads/headsize 256/MLP128/dropout.1; AdamLR.001 and early stopping; Wav2Vec2 feature extractor and transformers not frozen in fine-tuning (p. 3). Exact variant-specific hyperparameters partly referenced rather than reproduced. |
| [PAPER_13](01_INDIVIDUAL_PAPER_SUMMARIES/PAPER_13_ANALYSIS.md) | No named training corpus, train/test item counts, participant cohort size or clinical recruitment protocol established in reviewed text. Figure10 illustrates emotion/greeting/request intent classes (p. 5). | Model family/version, hyperparameters, split and independent test protocol NOT REPORTED. |
| [PAPER_14](01_INDIVIDUAL_PAPER_SUMMARIES/PAPER_14_ANALYSIS.md) | FER2013 for face and TESS for voice; selected training/validation counts and speaker-independent partition NOT REPORTED (p. 2). | Google Colab GPU; voice LSTM hidden64/32, ReLU, softmax, Adam/categorical cross-entropy; face CNN with pool/batchnorm/dropout/dense (pp. 2-3). |
| [PAPER_15](01_INDIVIDUAL_PAPER_SUMMARIES/PAPER_15_ANALYSIS.md) | An actively growing crowdsourced Kannada corpus; final speaker/recording/hour counts NOT REPORTED (pp. 3-4). Literature counts on p. 1 refer to other datasets. | No new trained ASR model or held-out predictive experiment reported; corpus intended for future training/testing (p. 4). |
| [PAPER_16](01_INDIVIDUAL_PAPER_SUMMARIES/PAPER_16_ANALYSIS.md) | FER2013 described as 35,887grayscale faces; CK+593sequences; custom validation set described without size, identity split or release (pp. 4-5). | TensorFlow/Keras; CNN16 epochs reported for one preliminary curve; additional epochs proposed; exact full optimized training protocol NOT REPORTED (pp. 4-6). |
| [PAPER_17](01_INDIVIDUAL_PAPER_SUMMARIES/PAPER_17_ANALYSIS.md) | No reproducibly identified named dataset, cohort/sample counts or clinical ground-truth protocol in the inspected methods/results (pp. 3-5). | CNN-BiLSTM training mentioned; exact layers, hyperparameters, splits, hardware and statistical uncertainty NOT REPORTED. |
| [PAPER_18](01_INDIVIDUAL_PAPER_SUMMARIES/PAPER_18_ANALYSIS.md) | Participant backgrounds mentioned but exact user count, recruitment and raw survey/test data NOT REPORTED (p. 5). | External API inference, no project training; exact model revision, prompts, independent feedback labels and split NOT REPORTED. |
| [PAPER_19](01_INDIVIDUAL_PAPER_SUMMARIES/PAPER_19_ANALYSIS.md) | 102 WCPS speech videos, about 7 minutes each;6 formative interviewees(4 experts/2 amateurs) and separate 8 evaluation participants(4 experts/4 amateurs) (pp. 3-4,8). | Uses pretrained feature extractors and corpus factor analysis, not a new clinical detector; recommendation uses Euclidean/cosine distances and heap retrieval (pp. 4-5). |
| [PAPER_20](01_INDIVIDUAL_PAPER_SUMMARIES/PAPER_20_ANALYSIS.md) | LibriStutter20 h source description, UCLASS128 speakers with 104 train/12 val/12 test reported, SEParound28k plus FluencyBankaround4k described; which corpus supports each reported result is not fully reconciled(pp. 4-6). | Five CNNs stated(one presence+four types), but results list repetition/prolongation/blocks/status; full architecture/hyperparameters and corpus-role consistency need verification. |
| [PAPER_21](01_INDIVIDUAL_PAPER_SUMMARIES/PAPER_21_ANALYSIS.md) | UCLASS described as 456 records/138 speakers, with LibriStutter additional validation later. Title says synthetic signals but UCLASS is principal corpus; exact synthetic construction, selected split identity and SMOTE ordering are not adequately reconciled(pp. 5-10). | Adam LR.001, batch 16, early stopping,50 epochs and 10 fold CV described; group isolation and within-fold-only SMOTE NOT REPORTED(pp. 8-10). |
| [PAPER_22](01_INDIVIDUAL_PAPER_SUMMARIES/PAPER_22_ANALYSIS.md) | 978identified publications,733after duplicates,44included severity/intelligibility articles; UA-Speech/TORGO and other condition corpora discussed; each has distinct patients/labels(pp. 2,6-10). | No unified training/testing experiment; protocols belong to reviewed studies. Study-specific numbers require original primary sources. |
| [PAPER_23](01_INDIVIDUAL_PAPER_SUMMARIES/PAPER_23_ANALYSIS.md) | Two classes of 47 students each at F university in China; September-December2023usage study; experimental use averages35 min/day(p. 3). Training corpus and separate recognition-test size NOT REPORTED. | No reproducible neural architecture/training schedule; education usage/evaluation rather than transparent model benchmark. |

## 3. Numerical findings ledger

This ledger transcribes the selected findings already recorded in the individual analyses. It contains training values, sample descriptors and illustrative outcomes as well as performance scores; these are deliberately labeled rather than treated as equivalent results. It is a traceable synthesis, not a ranking. It does not claim to transcribe every value hidden in plots or every result quoted from other publications.

| Paper | Endpoint | Author-reported value | Local PDF page(s) | Qualification |
|---|---|---|---|---|
| PAPER_01 | Whisper-small WER | 53% | 6 | Small-data result; no comparable baseline or uncertainty |
| PAPER_01 | Happy / surprise F1 | 0.7302 / 0.6904 | 5 | Class-wise expression performance |
| PAPER_01 | Fear / sad F1 | 0.3508 / 0.3781 | 5 | Uneven class performance |
| PAPER_01 | mBART BLEU after 3 epochs | 23.25 | 6 | Not a clinical conversation-quality metric |
| PAPER_01 | Engagement / very-effective rating | over 85% / over 75% | 6 | Participant counts and validated rubric not established |
| PAPER_02 | Most vowel-category precision/recall/F1 | exceed 80% | 5 | Threshold statement, not exact per-class table |
| PAPER_02 | Learner study | 62 participants; 3 weeks | 5 | Study size/duration, not proof of causal benefit |
| PAPER_03 | Proposed GNN accuracy / precision / recall / F1 | 95.1% / 94.4% / 91.8% / 92.5% | 4 | Table I; target/split not adequately specified |
| PAPER_03 | Training/testing loss | 0.2% as written | 4 | Loss units/definition unclear |
| PAPER_04 | Included literature | 231 studies; 16 disorders | 1,7-8 | Review counts, not training data or new model accuracy |
| PAPER_04 | Parkinson/dysarthria/voice disorder share | 77.5% | 8 | Review distribution, not population prevalence |
| PAPER_05 | RF average F1 balanced / imbalanced | 0.87 / 0.71 | 4 | Table V; train SEP-28k, test English Boli |
| PAPER_05 | SVM / LSTM / BiLSTM balanced average F1 | 0.65 / 0.58 / 0.61 | 4 | Table V; same stated setting |
| PAPER_05 | Whisper concatenated / speaker-wise WER | 4.55% / 21.27% | 4 | Table VI; aggregation changes result |
| PAPER_05 | Wav2Vec2 concatenated / speaker-wise WER | 29.22% / 55.81% | 4 | Table VI; exact model configuration requires checking |
| PAPER_05 | Read / spontaneous stutters per minute | 6.76 / 2.02 | 2 | Table IV; descriptive task difference, not intervention effect |
| PAPER_06 | CNN-BiLSTM accuracy / precision / recall / F1 | 89.2% / 88.5% / 87.9% / 88.2% | 4 | Table II, selected dataset |
| PAPER_06 | CNN-only accuracy | 84.3% | 6 | Conclusion; not independent replication |
| PAPER_06 | Feedback response latency | 85 ms average | 5 | Pre-recorded UCLASS preliminary feedback test |
| PAPER_06 | DAF / pitch alteration | 200 ms / +/-10% | 4-5 | Configured feedback, not recognition latency |
| PAPER_07 | CNN MFCC / WMFCC accuracy | 90% / 92% | 3 | Table I, endpoint labeled validation accuracy |
| PAPER_07 | BiLSTM MFCC / WMFCC accuracy | 81% / 83% | 4 | Table II, same naming ambiguity |
| PAPER_07 | CNN LPC / Mel / weighted Mel accuracy | 77% / 86% / 88% | 3 | Within-paper feature comparisons only |
| PAPER_08 | Formal testing with people who stutter | not yet conducted | 2 | Author-explicit limitation; no numeric clinical result |
| PAPER_09 | FluencyBank MFCC binary accuracy / F1 | 88.3% / 88.0% | 3-4 | Tables1-2 |
| PAPER_09 | SEP-28K+FluencyBank binary accuracy / F1 | 96.1% / 95.9% | 4 | Table 4; random mixture split, not external held-out corpus |
| PAPER_09 | Combined-feature CPU inference for 3s clip | 30 ms | 4 | i7-11700, average1000 trials; excludes feature cost |
| PAPER_09 | MFCC / phoneme extraction | 3 ms /153 ms | 4 | Authors estimate total near200 ms;3-second observation context remains |
| PAPER_10 | Experimental speaking-pace mean pre/post | 66% ->82% | 5 | Table 2; noise-adjusted scoring protocol |
| PAPER_10 | Experimental eye-contact mean pre/post | 59% ->85% | 5 | Table 2; no SpeechAI comparison |
| PAPER_10 | Control speaking-pace mean pre/post | 65% ->68% | 5 | Table 2 |
| PAPER_11 | Overall precision / recall | 0.737 /0.743 | 4 | Table II |
| PAPER_11 | mAP50 /mAP50-95 | 0.82 /0.82 | 4 | Table II; not automatically classification accuracy |
| PAPER_11 | Headline accuracy | 82.0% | 1,5 | Author label differs from mAP table |
| PAPER_11 | Happy mAP50 /mAP50-95 | 0.85 /0.95 | 4 | Internal anomaly: stricter averaged IoU mAP exceeds mAP50; do not silently correct |
| PAPER_12 | Reported average UAR increase | 1.81 percentage points as interpreted from percentage wording | 1 | Abstract, not universal per-split benefit |
| PAPER_12 | Reported best TA gain over baseline | 3.17 percentage points | 1 | Baseline/split compatibility must be preserved |
| PAPER_12 | E one-stage /method1 UAR | 60.88 /63.59 | 5 | Table V; same row family |
| PAPER_12 | E one-stage /method1 TA | 71.33 /71.52 | 5 | Table V; F1 and other splits do not all improve |
| PAPER_13 | Classification accuracy | approached90% | 6 | Qualitative prose, not exact validated cohort endpoint |
| PAPER_13 | Greeting examples | 3 correct;1 classified as request | 5 | Tiny illustrative matrix; population accuracy not established |
| PAPER_14 | Voice training /validation accuracy (prose) | 99.98% /90.68% | 4 | Table I instead labels90.68% test and 99.98% validation; unresolved |
| PAPER_14 | Voice training /validation loss | about 7e-5 /0.47 | 4 | Learning-curve prose; no clinical outcome |
| PAPER_15 | New predictive benchmark | NOT REPORTED | See individual analysis | Corpus/encoding contribution; no fabricated score |
| PAPER_16 | Preliminary CNN accuracy | approximately49% after 16 epochs | 5 | Stage-specific result; not final held-out deployment accuracy |
| PAPER_17 | Stuttering | 94.2% accuracy;1.5s | 5 | Author-reported; undefined test cohort |
| PAPER_17 | Articulation /speech delay | 91.5%;1.8s /92.3%;1.7s | 5 | Author-reported; not comparable to ASR WER |
| PAPER_17 | Apraxia /aphonia | 90.8%;1.9s /89.6%;2.0s | 5 | Author-reported |
| PAPER_17 | Dysarthria | 93.0%;1.6s | 5 | Prose result; table shown omits this row |
| PAPER_18 | Positive ease/UI/question relevance/feedback clarity | 80% /85% /90% /85% | 5 | Table II, denominator NOT REPORTED |
| PAPER_18 | Illustrative progress scores | around 60% ->75% ->85% or higher | 5 | Example observations, not controlled causal effect |
| PAPER_18 | Short/long question /agent switching latency | 3.0s /5.0s /1.5s | 5 | Table III, hardware/network/sample count NOT REPORTED |
| PAPER_19 | Watching-camera ratio association | p=0.265 | 4 | Table 1; nonsignificant association in this corpus, not universal no-effect |
| PAPER_19 | Speech-rate average association | p=0.198 | 4 | Table 1; not evidence against pace training generally |
| PAPER_19 | Formative/evaluation participants | 6 /8 | 3,8 | Separate studies; not 14 efficacy participants |
| PAPER_20 | Repetition accuracy /F1 | 0.48 /0.48 | 6 | Table IV |
| PAPER_20 | Prolongation accuracy /F1 | 0.54 /0.49 | 6 | Table IV |
| PAPER_20 | Blocks accuracy /F1 | 0.55 /0.48 | 6 | Table IV |
| PAPER_20 | Status accuracy /F1 | 0.63 /0.63 | 6 | Table IV |
| PAPER_21 | BiLSTM accuracy | 92.67% | 8 | Author comparison prose; not necessarily hybrid final result |
| PAPER_21 | Proposed tenfold accuracy | 92.85% | 10 | Different reported evaluation |
| PAPER_21 | UCLASS /LibriStutter average score | 93.36% /87.18% | 10 | Exact averaging/score definition unclear |
| PAPER_21 | Epoch 50 training /validation accuracy | 96.02% /93.84% | 10 | Learning curves, not independent test |
| PAPER_21 | Proposed correct /wrong predictions | 874 /57 | 9 | Denominator931; derived874/931 is93.88%, not a silently substituted author accuracy |
| PAPER_22 | Included evidence | 44 articles | 2 | Review count, not patient cohort |
| PAPER_22 | Reviewed audio /image accuracy ranges | 40.41-95.80% /72-99.20% | 11 | Secondary heterogeneous study ranges; not proof image features superior |
| PAPER_23 | Recognition /entity /intent accuracy | 90% or higher /85% /80% | 2 | Author assertions without fully specified benchmark |
| PAPER_23 | Synthesis satisfaction | 85% | 2 | Subjective evaluation cohort/rubric unclear |
| PAPER_23 | Learners and usage | 47 per class;35 min/day experimental average | 3 | Study descriptors, not controlled effect size |

## 4. Reusable definitions and aggregation rules

The following are methodological guidance for future SpeechAI experiments, not measurements from the reviewed papers.

- **WER:** `(substitutions + deletions + insertions) / reference words`. Preserve the reference transcript, normalization and aggregation rule. Pooled WER weights long utterances more strongly than the mean of speaker-level WERs. PAPER_05 Table VI, p. 4, reports Whisper 4.55% pooled versus 21.27% speaker-wise; those are different summaries, not an inconsistency to average away.
- **Event F1:** define the event type, one-to-one prediction/reference matching, timing tolerance and treatment of overlaps before computing precision/recall/F1. Clip-level type labels do not automatically provide event counts or timestamps.
- **UAR / macro-F1:** UAR gives each class equal weight through recall averaging. Macro-F1 and weighted-F1 are not interchangeable. Report per-class support and the class set, including whether fluent/no-stutter and blocks are present.
- **Regression MAE/RMSE:** express each error in the target's units. Agreement with a heuristic proxy label does not validate its clinical interpretation. Count errors on a 15-second crop cannot be compared with whole-session counts without a declared normalization/aggregation policy.
- **Detection mAP:** specify IoU thresholds and whether bounding-box localization is part of the task. PAPER_11's 82% headline must not be assumed to mean a held-out expression classification accuracy because the accompanying table reports mAP.
- **Human and educational outcomes:** identify the participant as the experimental unit; specify rater agreement, blinding, repeated-measure dependence and missing data. Report original versus transformed scores. PAPER_10 p. 2 explicitly adds random noise to outcomes; those values cannot be treated as untouched observations.
- **Latency:** separate capture-window duration, feature extraction, model inference, upload, queueing, cloud calls and rendering. PAPER_09 p. 4 reports feature/inference components for three-second windows; PAPER_18 p. 5 reports application response seconds. They answer different timing questions.

## 5. Dataset discrepancies that must survive manuscript drafting

1. Boli's 67 collected participants and 28 curated speakers are different populations. Table II gives 2.5 hours and p. 3 says about 2.8 hours. Keep the discrepancy visible until a versioned release resolves it (PAPER_05 pp. 2-3).
2. UCLASS appears as different recordings, speakers, annotated subsets and augmented chunks across PAPER_07 p. 2, PAPER_09 p. 2, PAPER_20 p. 4 and PAPER_21 pp. 5-6. Sharing the corpus name does not establish a shared test set.
3. Original SEP-28k corpus counts quoted by papers do not override SpeechAI's current local metadata: 37,370 total rows, including 27,922 SEP-28k-labeled records, as established in the unchanged project analysis. Missing/filtered clips and duplicate/overlap identity need a manifest, not an assumed canonical count.
4. AffectNet's approximate full size and PAPER_11 Table II's 5,404 evaluated images are not the same denominator (pp. 2, 4). Recovered image-class counts must not be described as the complete upstream corpus.
5. The Kannada collection paper provides no final corpus size or predictive benchmark (PAPER_15 pp. 3-4); keep it as a collection-method reference.
6. Reviews PAPER_04 and PAPER_22 count included articles, not patient recordings. Their heterogeneous performance ranges remain secondary evidence.

## 6. Data needed for a comparable SpeechAI experiment

Freeze source hashes, recording/speaker identifiers, label provenance, split IDs and crop boundaries. Validate natural versus synthetic speech, rights/consent, label disagreement and duplicate/overlapping segments. Use independently transcribed recordings for ASR and annotated events for detection; do not relabel disfluency ratios as WER. Keep task, language, severity, device and noise strata visible. Publish per-item predictions and analysis code alongside aggregate results where rights permit.

All result tables and graph-only values still requiring visual checks are listed in [11_REFERENCE_AND_CITATION_AUDIT.md](11_REFERENCE_AND_CITATION_AUDIT.md). Existing extraction artifacts were reused; no PDF extraction or external metadata query was repeated for this continuation.
