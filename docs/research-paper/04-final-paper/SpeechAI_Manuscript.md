# SpeechAI: Implementation and Evidence Audit of a Speech-Practice and Multimodal Feedback Prototype

Draft for author review. Evidence audit: 12 November 2026. Author details and target venue pending.

## Abstract

Speech-practice applications combine recognition, scoring and feedback, but implementation breadth does not establish measurement validity. This paper presents SpeechAI as a browser-based recording and batch-analysis prototype and examines the provenance and limitations of its outputs. The implemented system integrates pretrained Whisper transcription, transcript and timing heuristics, optional Wav2Vec2-based six-target regression, landmark-derived visual indicators and persisted practice history. A source-and-artifact audit is combined with a critical comparison of 23 supplied research papers and deterministic checks of selected functions. Forty-one Python files passed syntax parsing, seven existing assertions passed in an isolated harness, and five synthetic scoring checks passed. Inspection of a historical 25-epoch training log identified a minimum validation loss of 0.2596 at epoch 10; these records concern heterogeneous proxy targets and a row-random validation design, not an independently reproduced or speaker-disjoint test. The scoring checks expose an emotion default that can produce a perfect component value without emotion inference. Grammar and vocabulary scoring remain unpopulated, and the earlier streaming architecture remains proposed. The evidence supports a descriptive account of the implemented prototype and specific validity limitations. It does not establish clinical efficacy, improved communication skills, comparative predictive superiority or real-time end-to-end performance.

## Keywords

Speech practice; multimodal feedback; automatic speech recognition; Wav2Vec2; proxy-label validity; software evidence audit

## 1 Introduction

Communication practice can involve reviewing speech rate, lexical interruptions, pauses and visible presentation behavior. Automated interfaces can make these observations available within a repeated practice workflow. However, the same interface can combine fundamentally different constructs: transcription confidence, an event count, a predicted metadata value and a visual-geometry ratio. Reporting all of them as a single ability score can obscure what was actually observed. Reviews of speech-disorder and dysarthria research document heterogeneous datasets, targets and evaluation protocols [4,22]. These concerns motivate careful separation of software operation from validity and efficacy.

SpeechAI implements browser recording, session analysis, feedback and history. Its earlier design manuscript proposed a streaming architecture with audio, language and visual workers. The implementation instead exposes HTTP upload and result-retrieval paths, with batch processing and polling for video. This distinction changes the interpretation of responsiveness, concurrency and score availability. The present paper describes the actual implementation and audits its evidence; it does not report the proposed architecture as completed.

The study addresses three questions. RQ1: Which assessment components and data paths are implemented, and what do their outputs measure? RQ2: What do the saved training artifacts and isolated checks establish, and where does the evidence stop? RQ3: How do these boundaries compare with the supplied literature on acoustic detection, practice applications and multimodal analysis? The contribution is a traceable system description and a reproducible identification of measurement and implementation limitations. No claim of first integration, new backbone architecture or demonstrated therapeutic benefit is made.

The evidence base consists of the current working tree, 19 core project-analysis chapters, 23 supplied-paper analyses and their verified bibliography, and the audit of the previous survey manuscript. The literature set is bounded rather than a documented exhaustive search. The previous survey was available only as DOCX; its PDF pagination and publication status were not verified. It is treated as a design artifact, not external experimental evidence. No page-specific claim about that survey is required for this paper.

## 2 Literature Survey

### 2.1 Recognition, language resources and acoustic disfluency analysis

Pretrained ASR and speech representation models supply reusable components rather than project-specific clinical validation. Whisper provides the transcription backbone [24], while wav2vec 2.0 supplies self-supervised acoustic representations [25]. Boli evaluates stuttered speech and shows why pooled and speaker-wise WER should be distinguished [5]. Kannada corpus construction [15] and an integrated Malayalam interface [1] address language-specific resources and interaction, but neither establishes transfer to SpeechAI, whose inspected ASR path is configured for English. The Malayalam system also incorporates components absent from SpeechAI, including a language-adapted recognition model and conversational machinery.

Jouaiti and Dautenhahn compare MFCC and phoneme-based dysfluency classification [9]. Their headline configurations and timing boundaries must be preserved: the FluencyBank MFCC-only and combined-feature results are not interchangeable, and processing a three-second clip does not demonstrate zero-lookahead streaming. Weighted acoustic-feature comparisons [7], ClearFlow [6] and MFCC StutterNet [21] examine classification rather than SpeechAI's six-target regression. Reported validation/test terminology, speaker isolation and augmentation provenance constrain numerical comparisons. Wav2Vec2-based stutter classification [12] is a closer representation-level precedent, but UAR or classifier accuracy cannot be compared directly with regression loss or count MAE.

### 2.2 Practice, interview and therapy-oriented systems

EaseTalk supports scenario-based everyday conversation and allows participation-centered goals beyond maximizing fluency [8]. Smart Prep integrates external language-model services into interview practice [18], while the English virtual communication partner combines recognition, dialogue and learning support [23]. These systems demonstrate that integrated practice tools already exist; a universal absence-of-integration claim is not supported. Their reported satisfaction or system-generated progress must also be distinguished from independently measured improvement.

StutterAI combines detection, analysis and recommendations [20]. The broad therapy application described by Bandhavi and colleagues [17] and the gamified ASD communication tool [13] further illustrate integrated feedback and practice. Their intended diagnostic or therapeutic scope does not establish that SpeechAI performs those tasks. Formant-guided vowel correction [2] differs from transcript matching because it explicitly models acoustic vowel characteristics. Cross-cultural GNN guidance [3] motivates contextual interpretation, but graph construction and task comparability need clarification before borrowing numerical claims. The AI/VR study [10] supplies an example of a human-rating intervention design; its small sample and reporting limitations restrict inference.

### 2.3 Multimodal presentation feedback and visual constructs

SpeechMirror provides particularly relevant prior art through multimodal feature extraction, linked visual analysis and reference-speech comparison [19]. Its usability study is different from a test of diagnostic accuracy or learning efficacy. Voice-and-face communication feedback [14], CNN-oriented expression analysis [16] and YOLO-based facial-expression work [11] address neighboring visual tasks. Expression classification, camera-facing geometry, audience eye contact and internal emotional state are distinct constructs. Metric inconsistencies in the expression literature reinforce the need to report precisely what is measured rather than treating any face-related output as validated emotion.

Across this corpus, the most defensible open questions concern target validity, speaker-independent generalization, observation and processing latency, and feedback usefulness under missing or unreliable inputs. The reviews [4,22] provide secondary context; the primary studies provide task-specific precedents. Neither kind of evidence validates SpeechAI's fixed weights or proxy labels. Table 1 summarizes methodological relationships without reproducing heterogeneous benchmark percentages as a leaderboard.

Table 1. Selected methodological comparators; these are literature findings, not SpeechAI results.

| Study group | Relevance | Comparison boundary |
| --- | --- | --- |
| Boli; Kannada/Malayalam resources [1,5,15] | ASR robustness and language resources | Language, speaker aggregation and dataset roles differ |
| Acoustic classifiers [6,7,9,12,21] | Event features and pretrained representations | Classification endpoints differ from proxy regression |
| EaseTalk; Smart Prep; virtual partner [8,18,23] | Practice and generated feedback | Usability, dialogue and acoustic correctness are separate |
| StutterAI; therapy and ASD apps [13,17,20] | Integrated feedback and history | Application scope does not demonstrate clinical benefit |
| Vowel, cultural and VR systems [2,3,10] | Target-specific feedback and human rubrics | Different targets and limited study comparability |
| SpeechMirror [19] | Multimodal reflection and linked analysis | Usability/association evidence is not causal efficacy |
| Visual expression systems [11,14,16] | Expression-learning alternatives | Not equivalent to landmark geometry or inner emotion |
| Reviews [4,22] | Validation and dataset heterogeneity | Secondary evidence, not pooled shared-task rankings |

## 3 Methodology

### 3.1 Study design and evidence controls

The study combines static implementation inspection, read-only artifact analysis and isolated deterministic checks. Evidence is classified as implemented when an invoked source path exists; partial when a required producer or behavior is incomplete; proposed when it occurs in design plans only; and not verified when execution or supporting data are unavailable. Source existence is not counted as successful runtime operation. Current source takes precedence when previous prose conflicts with it. A separate claim-to-source ledger accompanies the manuscript.

The audit reused completed extraction and identity verification for the 23 supplied research PDFs, their comparison matrix and BibTeX. It cross-checked the old survey against that corpus and inspected additional source locations when needed. It did not restart a systematic literature search or infer novelty from reference counts. Application startup, network model inference, database mutation, checkpoint deserialization, full integration tests, and participant studies were not performed. The audit records before/after hashes for protected application and prior-analysis files; all new artifacts are confined to the Stage 4 directory.

Selected tests are executed by extracting functions through Python AST into a controlled namespace. This avoids application startup side effects. Seven existing assertion functions and five video-scoring fixture cases are checked. Such extraction does not reproduce import resolution, configuration, provider behavior or service concurrency; those are explicit external-validity limitations. The model-history JSON is inspected separately as a historical artifact and is not rerun or described as a newly trained model.

### 3.2 Implemented architecture and session flow

The frontend uses React and browser media APIs to record audio/video. Recorded media are submitted through multipart HTTP. The FastAPI backend converts audio with FFmpeg, obtains Whisper transcription and computes transcript/timing features. The audio endpoint may replace component scores with an optional local regression output. The video route schedules a background coroutine, processes media and sampled landmarks, stores a report in MongoDB, and exposes status/report retrieval. The video frontend polls at 1.5-second intervals. MongoDB-backed histories and a process-local job cache serve different persistence roles.

![Figure 1. Implemented batch request paths. Solid paths summarize source-level operations; execution success and production deployment are not implied. Grammar/vocabulary inference and streaming workers are absent from this diagram because they remain proposed.](figure1_architecture.png)

*Figure 1. Implemented batch request paths. Solid paths summarize source-level operations; execution success and production deployment are not implied. Grammar/vocabulary inference and streaming workers are absent from this diagram because they remain proposed.*

The backend is an integrated service, not evidence of independently deployed language/audio/video workers. Synchronous model, FFmpeg and vision operations occur within the video coroutine, so asynchronous scheduling alone does not demonstrate parallel nonblocking processing. Browser getUserMedia/MediaRecorder use does not establish a WebSocket or peer-connection streaming gateway. Frames are sampled at 5 fps and summarized in five-second windows; configured sampling rate is not measured inference throughput.

Table 2. Implemented and proposed component boundary.

| Component | Implemented operation | Status / limitation |
| --- | --- | --- |
| ASR | Local pretrained Whisper base; English transcription | Implemented path; runtime accuracy not tested here |
| Audio rules | Transcript patterns, gaps, rate and confidence | Proxy features; no validated clinical event model |
| Local acoustic scorer | Wav2Vec2 backbone plus project regression layers | Optional; proxy targets and 15-second input cap |
| Visual analysis | MediaPipe face/pose geometry on sampled frames | Observable-behavior proxies |
| Emotion | Fixed distribution/default negative-emotion fraction | Placeholder, not emotion recognition |
| Grammar and vocabulary | Fusion schema accepts G/V | No independent score producer established |
| Storage and feedback | Session reports, advice and practice history | No demonstrated longitudinal or clinical benefit |
| Streaming language/vision workers | Earlier design describes WebSocket, BERT/DeepFace | Proposed; excluded from implemented methods |

### 3.3 Speech features and the audio heuristic score

Audio preparation produces 16 kHz mono input. Whisper is invoked with word timestamps and English settings. Lexical patterns, repetitions and temporal gaps contribute to filler, repetition and long-pause counts; acoustic gap heuristics are not a trained phoneme classifier. For a word count N>0, counts f, r and p denote detected fillers, repetitions and pauses. Duration T is expressed in seconds. Speaking rate is defined by Equation 1; unlike the earlier survey, seconds and minutes are not mixed.

$$
v=60N/T\tag{1}
$$

v = 60 N / T, with T in seconds and v in words per minute.

The audio endpoint estimates duration from the first/last ASR-segment span and uses 1 second if the result is nonpositive. This fallback prevents a zero denominator but is not an observed duration and can distort a rate for failed or sparse transcription. The audit corrects earlier documentation that described a WAV-duration fallback. Let C10(x)=min(10,max(0,x)). Audio heuristic components are defined in Equation 2, with a separate piecewise rate term.

$$
s_f=C_{10}(10-40f/N),\quad s_r=C_{10}(10-50r/N),\quad s_p=C_{10}(10-60p/N)\tag{2}
$$

s_f=C10(10-40f/N); s_r=C10(10-50r/N); s_p=C10(10-60p/N).

$$
s_v=\left\{\begin{array}{ll}C_{10}(10-(120-v)/12),&v<120,\\10,&120\leq v\leq150,\\C_{10}(10-(v-150)/15),&v>150.\end{array}\right.\tag{3}
$$

s_v=C10(10-(120-v)/12) below 120 WPM; 10 at 120-150 WPM; C10(10-(v-150)/15) above 150 WPM.

$$
S_a=0.20s_f+0.25s_r+0.20s_p+0.20s_v+0.15C_{10}(10(\ell+1))\tag{4}
$$

S_a=0.20 s_f+0.25 s_r+0.20 s_p+0.20 s_v+0.15 C10(10(ell+1)); ell is mean ASR log probability.

These penalties and weights are implementation constants, not empirically established population norms. The clarity term is ASR confidence rather than phonetic correctness. Where reference text exists, jiwer-based text WER and sequence-matching alignment are available; reference-conditioned WER is distinct from that confidence term. A word-text match does not measure articulatory placement or constitute phoneme alignment.

### 3.4 Optional acoustic regression and target construction

The local model uses facebook/wav2vec2-base with a project-defined attentive-pooling layer and a six-output regression head. Input is mono 16 kHz audio with peak normalization and a maximum 15-second span. The training loader randomly crops longer recordings, whereas validation/deployment take the initial span. Whole-recording targets are not correspondingly relabeled after cropping. This can create a mismatch between the observed span and count/rate targets. Attention pools hidden frames but has not been validated as event localization or an explanation of speech quality.

$$
a_t={\exp(g(h_t))\over\sum_{u\in M}\exp(g(h_u))},\qquad z=\sum_{t\in M}a_th_t\tag{5}
$$

For unmasked feature frames M, a_t=exp(g(h_t))/sum_u exp(g(h_u)), and z=sum_t a_t h_t. Padding is masked in source by a large negative attention score.

The attention network is Linear-Tanh-Linear. The pooled representation enters Linear(256), LayerNorm, GELU and dropout 0.2, followed by Linear(128), LayerNorm, GELU and dropout 0.1, then Linear(6). Here the first projection takes the backbone hidden size as input. Targets are WPM, filler count, stammer count, pause count, clarity and a field named wer. The last field is constructed from disfluency metadata rather than a reference transcript; it must therefore be described as proxy WER. Counts are continuous predictions, not observed integer event annotations.

$$
\widetilde y_j=(y_j-\mu_j)/\sigma_j,\qquad \mathcal L={1\over BJ}\sum_{i=1}^{B}\sum_{j=1}^{J}\lambda_j H(\widehat{\widetilde y}_{ij}-\widetilde y_{ij})\tag{6}
$$

Targets use train-fitted z-scores. For B items and J=6 targets, loss is the mean of lambda_j times SmoothL1 residual loss, with beta=1; H(e)=0.5 e^2 for |e|<1 and |e|-0.5 otherwise.

Default target weights are [1,1.2,1.2,1,1.5,1.5]. Code also permits MSE instead of SmoothL1. The inspected training CLI uses 25 epochs, batch size 8, head/pooling learning rate 1e-4, backbone learning rate 2e-5 and AdamW weight decay 0.01; the dataclass epoch default is 30. The scheduler is cosine annealing. The backbone is frozen for five warmup epochs, then unfrozen with the convolutional feature extractor frozen. These are code defaults, not a recovered configuration proving how the historical checkpoint was produced.

Training uses a row-random 80/20 split with default seed 42, and fits target standardization on training rows only. No speaker/session grouping is enforced. The metadata contains 37,370 rows, partitioned by source label as shown in Table 3. These are not counts of unique speakers or independently verified clinical samples. Source-specific event/vote semantics and generated targets prevent treating all rows as a homogeneous ground-truth dataset. Dataset provenance, authoritative licenses and annotation reliability still require verification.

Table 3. Current metadata inventory and target validity; counts were re-read from metadata.csv in this audit.

| Source label | Rows | Important target limitation |
| --- | --- | --- |
| UCLASS | 4,712 | Event-derived counts plus constructed words/rate/clarity/wer |
| LibriStutter | 4,736 | Timed annotations and synthetic-stutter source; fillers set to zero |
| SEP-28k | 27,922 | Annotator-vote fields mapped to count-like targets |
| Total | 37,370 | Heterogeneous metadata rows; not unique participants |

At inference, predictions are inverse-standardized and constrained: values are nonnegative, clarity is capped at 10 and proxy WER at 1. A composite uses estimated count penalties and rate slopes different from Equations 2-4. A finite local score can replace audio response scores while previously computed transcript counts and advice remain. Consequently score, explanation and recording span may have different provenance. The Wav2Vec2 backbone is pretrained; the project supplies adaptation layers and training code rather than training the speech representation from scratch.

### 3.5 Video features, partial fusion and missingness

Video analysis extracts ASR-based speech features and face/pose geometry from sampled frames. Let C100 clamp to [0,100], q be pause-duration fraction, and ell the ASR mean log probability. Video filler density and clarity are defined in Equation 7. Unlike the audio endpoint, video pause scoring uses a duration ratio. The filler/repetition reference rates are 4 and 2 events per 100 words, and the pause reference is 0.25.

$$
R_f={100f\over\max(1,N)},\quad S_f=C_{100}(100(1-R_f/4)),\quad P=C_{100}(100(\ell+1.5)/1.5)\tag{7}
$$

R_f=100 f/max(1,N); S_f=C100(100(1-R_f/4)); P=C100(100(ell+1.5)/1.5). P is ASR-confidence normalization.

$$
F={1\over4}(S_f+S_q+S_r+S_v)\tag{8}
$$

F=(S_f+S_q+S_r+S_v)/4; S_q=C100(100(1-q/0.25)), S_r=C100(100(1-(100r/max(1,N))/2)).

Video rate has task-specific ideal bands: 120-150 WPM for free talk, 110-140 for interviews and 125-155 for presentations. It decreases from 100 by 1.5 points per WPM below the band and 1.2 above. Visual N combines camera-facing ratio, head stability and optional posture. With posture available their weights are 0.40/0.30/0.30; without it, code uses 0.55/0.45 for camera/head. These are design heuristics, not learned communication-effectiveness weights.

Below 50% face presence, visual N and emotion E are unavailable. Otherwise E depends on a negative-emotion fraction that defaults to zero, while session emotion distributions are fixed. No trained expression model is invoked on this path. Grammar G and vocabulary V have no independent producers. Numeric availability is therefore not synonymous with a valid observed signal. Some window defaults can also create favorable feature values when observations are empty.

$$
w_i^\prime={w_i\over\sum_{j\in A}w_j},\qquad S_v^{\rm overall}=\sum_{i\in A}w_i^\prime s_i\tag{9}
$$

For A={i: score_i is not None}, normalize available weights then sum component scores. Source rounds weights to four decimals and the final score to one decimal; all missing returns zero with an unavailable list.

Default weights are F=0.30, P=0.15, N=0.25, E=0.10, G=0.10 and V=0.10. This aggregation avoids using None entries, but it does not reject fabricated or low-quality numeric defaults. Sessions with different A have different effective score meanings. The video overall score must not be conflated with the audio heuristic or regression composite. Figure 2 summarizes this provenance distinction.

![Figure 2. Three score paths and their output provenance. The local acoustic branch is optional; unavailable G/V and placeholder emotion prevent a validated six-dimension interpretation.](figure2_provenance.png)

*Figure 2. Three score paths and their output provenance. The local acoustic branch is optional; unavailable G/V and placeholder emotion prevent a validated six-dimension interpretation.*

### 3.6 Evaluation definitions and reproducibility scope

For reference-conditioned ASR evaluation, WER=(substitutions+deletions+insertions)/reference words, with a declared token-normalization and empty-reference policy. An unconditioned proxy prediction cannot replace this definition. For parameter validation, MAE and RMSE compare predictions with specified target values in native units. Current evaluation code computes these quantities against supplied metadata, not independently collected expert ratings. No such held-out human evaluation is reported in this study.

$$
{\rm MAE}_j={1\over n}\sum_i|\widehat y_{ij}-y_{ij}|,\qquad {\rm RMSE}_j=\sqrt{{1\over n}\sum_i(\widehat y_{ij}-y_{ij})^2}\tag{10}
$$

MAE and RMSE require paired predictions/references for the same target and span. They are not classification accuracy or evidence of therapy benefit.

The video worker computes processing time divided by media duration. Its timer ends before later database writes/cleanup and excludes upload, pre-worker wait/model acquisition, polling and rendering. Therefore its RTF is a scoped processing ratio, not user-visible end-to-end delay. No latency, throughput, hardware or concurrency measurements are reported here. A future benchmark must timestamp the actual request-to-feedback path and separate cold/warm conditions.

## 4 Results and Discussion

### 4.1 Reproduced static and isolated-check findings

All 41 Python files under backend and speech_scoring_model parsed successfully. Seven selected pre-existing assertion functions passed in the controlled AST harness: password hashing, tokens, filler detection, stammer detection, feedback-condition evaluation, pronunciation-text alignment and buffered TTS collection. The harness uses controlled dependencies and an audit-only signing constant. It bypasses application imports, so the result is explicitly not a full test-suite, security, API or deployment pass.

Five additional deterministic fixture cases executed the actual pure video scoring functions with literal configuration values. Their inputs and outputs are reported in Table 4. Fixtures are synthetic and contain no participant observations. They reveal code behavior that must be considered before treating a score as a research measurement.

Table 4. Reproduced synthetic scoring fixtures; no model inference, participant data or empirical accuracy is involved.

| Fixture | Observed output | Interpretation |
| --- | --- | --- |
| N=100, f=4, r=2, q=.25, WPM=135, ell=-.5 | F=25.0; P=66.7 | Filler, repeat and pause terms reach zero; rate remains 100 |
| Face=.8, camera=.7, motion=0, posture=1; no emotion input | N=100.0; E=100.0 | Perfect E can result from the missing-input default |
| Face presence=.49 | N=None; E=None | Explicit low-face-presence branch masks both |
| F=P=50, N absent; E=100 vs E absent | Overall 59.1 vs 50.0 | A default E can increase aggregate score |
| All components unavailable | Overall 0.0 | Zero is returned despite no available measurement |

The increase from 50.0 to 59.1 is a deterministic counterexample, not an estimate of bias in deployed users. It establishes that a favorable default can influence fusion. A missingness-aware interpretation should distinguish not observed from observed good performance, display component provenance and avoid interpreting an all-missing zero as poor ability. Those improvements remain recommendations; no scoring code was modified for this paper.

### 4.2 Historical training-artifact observations

The saved training_history.json contains 25 train/validation epochs and six-target MAE records. The minimum validation loss is 0.25959766175660554 at epoch 10. Training loss decreases from 0.4369028917426749 to 0.038476076674084626. Figure 3 replots those stored values without retraining or interpolation of missing experiments. Table 5 reports MAEs at the epoch selected by minimum aggregate validation loss, not each target's individually best epoch.

![Figure 3. Historical training and validation loss re-read from the repository JSON. The curve is recorded artifact evidence, not a newly reproduced training run or independent test. Epoch 10 minimizes recorded validation loss.](figure3_history.png)

*Figure 3. Historical training and validation loss re-read from the repository JSON. The curve is recorded artifact evidence, not a newly reproduced training run or independent test. Epoch 10 minimizes recorded validation loss.*

Table 5. Recorded validation MAEs at epoch 10; heterogeneous proxy references, not expert ratings or test-set performance.

| Target field | Recorded MAE | Interpretation limit |
| --- | --- | --- |
| wpm | 13.431 | Words/minute; target may be estimated from metadata |
| filler_count | 0.302 | Count-like target with source-specific semantics |
| stammer_count | 0.413 | Constructed disfluency count-like target |
| pause_count | 0.391 | Different pause definitions across source corpora |
| clarity | 0.969 | Heuristic 0-10 target, not independent perceptual quality |
| wer | 0.116 | Disfluency proxy, not reference-conditioned ASR WER |

The historical log does not establish the checkpoint's corresponding epoch, hardware, environment, original split membership or dataset revision. A row-random split in the inspected code does not demonstrate speaker independence. Whole-recording labels combined with cropped audio further limit interpretation. The training/validation gap is observable, but its cause cannot be established without controlled experiments. No confidence interval, test prediction file or comparison baseline is supplied; no numerical superiority claim follows.

### 4.3 Interpretation relative to prior work

The implementation shares reusable recognition and representation components with prior systems [1,5,12,24,25], and shares feedback/history goals with integrated applications [8,18,20]. It does not implement the acoustic event classifiers [6,7,9,21], vowel-formant correction [2], GNN cultural model [3] or reference-video analytics of SpeechMirror [19]. These distinctions are methodological boundaries rather than a ranking of systems. The supplied publications' classification, WER, usability and timing findings have not been transferred into the SpeechAI result tables.

A practical lesson is that interface completeness and evidence completeness are independent. A persisted report can contain a real observed ratio, an optional model prediction and a placeholder value in adjacent fields. Aggregation can be mathematically defined while its construct validity remains unresolved. The same applies to literature benchmarks: a verified DOI establishes identity, not equivalent tasks, uncontaminated splits or efficacy. The contribution of this audit is to expose those distinctions in a reproducible form, not to demonstrate a new treatment or state-of-the-art detector.

### 4.4 Limitations and remaining research

This is a source/artifact study of one working tree with selected isolated tests, not a deployed-system evaluation. Dependency/import compatibility, frontend behavior, model inference, database operations, concurrent jobs and external generation services were not exercised. The literature selection is limited to 23 supplied papers; no global novelty or systematic-review completeness is claimed. The previous survey's missing PDF pagination does not affect current code evidence, but its page-specific citations cannot be verified.

Security and lifecycle limitations also constrain participant-study readiness. Static inspection identifies incomplete video bearer verification, missing ownership checks in status retrieval, anonymous fallbacks and insufficiently demonstrated retention/deletion controls. No secret values or personal records are reproduced. A production/privacy assurance would require fixes and separate verification. Authorship, affiliations, funding, conflicts, ethics determinations and data-release permissions remain author-confirmed submission information; they are not inferred from repository files.

Future experiments should use speaker/session-disjoint data with direct reference transcripts and independently annotated events; fit thresholds only on development data; report component-level errors and uncertainty; and compare compatible rules/regression or speech-only/multimodal variants. Human-rating agreement must precede claims about rating accuracy. Feedback usefulness and learning outcomes need separately designed studies with appropriate consent and independent outcomes. Streaming, language scoring and trained expression inference should remain labeled future features until implemented and evaluated. No expected gain is presented as a result.

## 5 Conclusion

SpeechAI implements a browser-based speech-practice and batch multimodal-feedback workflow using pretrained ASR, rule-derived features, optional adapted acoustic regression, visual landmarks and persistent history. The evidence audit reproduces syntax and isolated-function checks and documents historical proxy-target training records. It also identifies non-equivalent score paths, label/span mismatches and placeholder-based fusion behavior. These findings support a bounded implementation account and a concrete validation agenda. They do not establish clinical efficacy, comparative accuracy, improved communication ability or end-to-end real-time performance. A subsequent empirical study requires independently grounded targets, leakage-controlled evaluation, genuine missingness handling and task-specific human outcomes.

## References

[1] Sanju Bhaskar, Cerene Mariam Abraham. AI-Based Communication Interface for Special Needs Children. 2025 International Conference on Information, Implementation, and Innovation in Technology (I2ITCON) (2025), 1-7. https://doi.org/10.1109/I2ITCON65200.2025.11210575

[2] Jianying Deng, Chuang Liu, Zixin Zhou. AI-Based English Vowel Formant Recognition and Pronunciation Correction Platform. 2024 5th International Conference on Information Science and Education (ICISE-IE) (2024), 61-66. https://doi.org/10.1109/ICISE-IE64355.2024.11025451

[3] M. Sarada Devi, Bhuvaneswari Pagidipati, K. Chandra Sekhar, P. Kavitha, K.R. Praneeth, Fredrick Ruban Alphonse. AI-Driven Cross-Cultural Communication Enhancer for English Learners: Bridging Language and Cultural Understanding. 2024 4th International Conference on Innovative Sustainable Computational Technologies (CISCT) (2024). https://doi.org/10.1109/CISCT62494.2024.11134221 Pagination unresolved between supplied PDF and registry.

[4] M. S. Remya, Raghu Raman, Ravi Sankaran, Vinod Namboodiri, Prema Nedungadi. Artificial Intelligence for Speech Classification and Enhancement of Speech and Language Disorders: Techniques, Applications, and Future Directions. IEEE Access (2025), 13; 177136-177159. https://doi.org/10.1109/ACCESS.2025.3620114

[5] Ashita Batra, Mannas Narang, Neeraj Kumar Sharma, Pradip K. Das. Boli: A dataset for understanding stuttering experience and analyzing stuttered speech. ICASSP 2025 - 2025 IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP) (2025), 1-4. https://doi.org/10.1109/ICASSP49660.2025.10888349

[6] Suketha, Vrinda U N, Thejaswini K, Brundha Hegde, Khushi Rai. ClearFlow: Deep Learning-Based Fluency Enhancer for Stuttered Speech. 2025 Second International Conference on Computing, Semiconductor, Mechatronics, Intelligent Systems and Communications (COSMIC) (2025), 263-268. https://doi.org/10.1109/COSMIC67569.2025.11380940

[7] Nilanjan Banerjee, Nilambar Sethi, Samarjeet Borah. Deep Analysis of MFCC, LPC, MEL Spectrogram, and Weighted Features to Classify Stuttered and Non-Stuttered Speech. 2025 5th International Conference on Emerging Research in Electronics, Computer Science and Technology (ICERECT) (2025), 1-5. https://doi.org/10.1109/ICERECT65215.2025.11376013

[8] Marco Faggiani, Malik Muhammad Qirtas, Pauline Frizelle, Fiona Ryan, Nicole Muller, Andrea Visentin. DEMO: EaseTalk: An LLM-Driven Speech Practice Tool for Real-Life Scenarios. 2025 IEEE International Conference on Smart Computing (SMARTCOMP) (2025), 246-248. https://doi.org/10.1109/SMARTCOMP65954.2025.00045

[9] Melanie Jouaiti, Kerstin Dautenhahn. Dysfluency Classification in Stuttered Speech Using Deep Learning for Real-Time Applications. ICASSP 2022 - 2022 IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP) (2022), 6482-6486. https://doi.org/10.1109/ICASSP43922.2022.9746638

[10] Roberto Gomez Tobias, Jorge Alvarez, Martha Lorena Martinez Torres, Javier Armando Gonzalez Lozano. Enhancing Communication Skills in Higher Education Through Artificial Intelligence and Virtual Reality. 2025 Institute for the Future of Education Conference (IFE) (2025), 1-8. https://doi.org/10.1109/IFE63672.2025.11024614

[11] Humaira Helen, Md. Uzzal Mia, Ahmad Tarmizi Abdul Ghani, Rinku Islam, Md. Sarwar Hosain, Md. Omar Faruk. Enhancing Real-Time Facial Emotion Detection with YOLOv12 Architecture. 2025 International Conference on Electrical Engineering and Informatics (ICEEI) (2025), 1-6. https://doi.org/10.1109/ICEEI68459.2025.11330266

[12] Madhurima Sen, Pradip K. Das. Enhancing Stuttering Detection and Classification Using Wav2Vec2.0. 2024 4th International Conference on Artificial Intelligence and Signal Processing (AISP) (2024), 1-5. https://doi.org/10.1109/AISP61711.2024.10870651

[13] Kanagamalliga S, Vinayagam P, Sowmithra R, Reshma S. Gamified Conversational AI Tool for Improving Social and Emotional Skills in Children with Autism Spectrum Disorder. 2025 7th International Conference on Innovative Data Communication Technologies and Application (ICIDCA) (2025), 1443-1448. https://doi.org/10.1109/ICIDCA66325.2025.11280424

[14] Swati V. Jadhav, Sandip R. Shinde, Devanshu K. Dalal, Tanishq M. Deshpande, Avinash S. Dhakne, Yash M. Gaherwar. Improve Communication Skills using AI. 2023 International Conference on Emerging Smart Computing and Informatics (ESCI) (2023), 1-5. https://doi.org/10.1109/ESCI56872.2023.10099941

[15] Praveen N, Shashidhar Kini. Phoneme based Kannada Speech Corpus for Automatic Speech Recognition System. 2022 IEEE International Conference on Distributed Computing and Electrical Circuits and Electronics (ICDCECE) (2022), 1-5. https://doi.org/10.1109/ICDCECE53908.2022.9793010

[16] Rajkumar Komati, Shivani Shamkuwar, Vaidehi Satfale. Real Time Analysis and Recognition of Facial Expressions. 2025 International Conference on Sustainable Technologies for Humanity and Smart World (HSWTech) (2025), 1-7. https://doi.org/10.1109/HSWTech64936.2025.11277426

[17] M. Sree Sai Bandhavi, Y. Gireesha, A. Navya Sree, Y. Bhavya Sree, Bala Gangadhara Gutam. Simplifying Techniques For Speech Therapy With Cutting-Edge Application. 2025 3rd International Conference on Advancements in Electrical, Electronics, Communication, Computing and Automation (ICAECA) (2025), 1-7. https://doi.org/10.1109/ICAECA63854.2025.11012593

[18] Rajal M. Marvaniya, Avi S. Acharya, Dipali M. Detroja, Vipul K. Dabhi, Harshadkumar B. Prajapati. Smart Prep: AI Based Interactive Interview Preparation System. 2025 4th OPJU International Technology Conference (OTCON) on Smart Computing for Innovation and Advancement in Industry 5.0 (2025), 1-6. https://doi.org/10.1109/OTCON65728.2025.11070972

[19] Zeyuan Huang, Qiang He, Kevin Maher, Xiaoming Deng, Yu-Kun Lai, Cuixia Ma, Sheng-feng Qin, Yong-Jin Liu, Hongan Wang. SpeechMirror: A Multimodal Visual Analytics System for Personalized Reflection of Online Public Speaking Effectiveness. IEEE Transactions on Visualization and Computer Graphics (2024), 30; 1; 606-616. https://doi.org/10.1109/TVCG.2023.3326932

[20] B.A.T.P. Benthota Arachchi, J.M.I.P. Sanjeewa, H.M.A.H. Wijesooriya, M.C. Chandrasena, Jenny Kishara, Thamali Kelegama, V.M. Rajapakse. StutterAI: Virtual Assistant for Stutter Detection and Analysis Through Machine Learning and Natural Language Processing Approaches. 2023 5th International Conference on Advancements in Computing (ICAC) (2023), 525-530. https://doi.org/10.1109/ICAC60630.2023.10417150

[21] Muhammad Abubakar, Muhammad Mujahid, Khadija Kanwal, Sajid Iqbal, Muhammad Nabeel Asghar, Abdullah Alaulamie. StutterNet: Stuttering Disfluencies Detection in Synthetic Speech Signals via Mel Frequency Cepstral Coefficients Features Using Deep Learning. IEEE Access (2024), 12; 99308-99320. https://doi.org/10.1109/ACCESS.2024.3429343

[22] Afnan Al-Ali, Somaya Al-Maadeed, Moutaz Saleh, Rani Chinnappa Naidu, Zachariah C. Alex, Prakash Ramachandran, Rajeev Khoodeeram, Rajesh Kumar M. The Detection of Dysarthria Severity Levels Using AI Models: A Review. IEEE Access (2024), 12; 48223-48238. https://doi.org/10.1109/ACCESS.2024.3382574

[23] Wang Xiaoyu. Virtual Communication Partner for English Learning Based on Speech Recognition. 2024 IEEE 7th Eurasian Conference on Educational Innovation (ECEI) (2024), 365-368. https://doi.org/10.1109/ECEI60433.2024.10510812

[24] A. Radford, J. W. Kim, T. Xu, G. Brockman, C. McLeavey, I. Sutskever. Robust Speech Recognition via Large-Scale Weak Supervision. Proceedings of the 40th International Conference on Machine Learning, PMLR 202, 28492-28518 (2023). https://proceedings.mlr.press/v202/radford23a.html

[25] A. Baevski, Y. Zhou, A. Mohamed, M. Auli. wav2vec 2.0: A Framework for Self-Supervised Learning of Speech Representations. Advances in Neural Information Processing Systems 33 (2020). https://proceedings.neurips.cc/paper_files/paper/2020/hash/92d1e1eb1cd6f9fba3227870bb6d7f07-Abstract.html
