> Proposed research only. No baseline was trained, dataset regenerated, participant recruited or performance measured during this literature review. Suggested changes require a separate implementation task.

# Potential baselines and experiments

## 1. Select baselines by compatible task

| Candidate | Literature motivation | Feasible role | Conditions before comparison |
|---|---|---|---|
| Current deterministic SpeechAI rules | Existing project source; PAPER_09 pp. 2-4 supports separating acoustic inputs | Required internal reference for event heuristics and score selection | Freeze thresholds, normalizers and source versions; use independent event annotations |
| Lexical-only filler matching | Current `detect_fillers`; context from PAPER_08 p. 2 | Isolate whether acoustic gap rules add useful detections | Match event identity/timing, genuine lexical use and ASR omissions |
| Training-target mean / simple linear regression | General experimental control, proposed here; not claimed as an implemented paper baseline | Reveal how much apparent proxy prediction exceeds a trivial predictor | Fit only training data; retain units and source-specific evaluation |
| MFCC means/derivatives + RF/SVM | PAPER_05 pp. 3-4; PAPER_07 pp. 2-4 | Lightweight stutter presence/type reference | Direct class/event labels and grouped split; not pseudo-WER regression by default |
| CNN / CNN-BiLSTM acoustic heads | PAPER_06 pp. 3-5; PAPER_07 pp. 2-4; PAPER_09 pp. 2-4 | Test temporal modeling on the same acoustic task | Reproduce selected architecture/input windows and include complete feature cost |
| Frozen Wav2Vec2 + mean pooling + linear head | PAPER_12 pp. 2-5 motivates representation/head comparison | Strong internal reference for SpeechAI attention/fine-tuning | Same checkpoint revision, labels, input duration, splits and target scaler |
| Wav2Vec2 attention head, with/without fine-tuning | Actual SpeechAI architecture | Determine head and backbone contributions | Align crop-local labels and preserve training-only fitting |
| Whisper base with/without filler prompt | Actual ASR configuration; PAPER_05 pp. 3-4 motivates ASR evaluation | Test transcription and disfluency preservation | Same model revision/audio/references; compare speaker-wise and pooled WER |
| Speech-only / speech plus observed visual cues | PAPER_19 pp. 4-9 | Assess incremental usefulness of video feedback | Disable or mark fixed emotion and unmeasured language dimensions unavailable; independent ratings |
| Preset / current generated advice / qualified-rater-approved advice | PAPER_08 pp. 2-3; PAPER_18 pp. 5-6 | Feedback usefulness and safety comparison | Blinded rubric, model/prompt/version log, appropriate ethics/consent |

These are candidate configurations, not assertions that their implementations or evaluation artifacts are present in the repository. Exact published checkpoints, source code or data rights must be verified before claiming a replication. The name StutterNet alone is not a sufficient baseline specification.

## 2. Experiments directly connected to implemented features

### E01 - ASR accuracy and filler preservation

**Question:** Does the configured filler prompt preserve annotated disfluencies without worsening ordinary transcription?

Compare the existing Whisper-base setup with the same model and decoding parameters except the prompt. Keep audio, normalization and reference transcript fixed. Include fluent/disfluent, read/spontaneous and noise/device strata. Primary endpoint: predeclared filler event F1 with one-to-one matches; secondary endpoints: pooled and speaker-wise WER, omission/hallucination rates and latency. A qualified annotator must distinguish a genuine discourse word from a hesitation.

**Evidence link:** PAPER_05 pp. 3-4 shows aggregation sensitivity; PAPER_08 p. 2 illustrates transcript-conditioned disfluency analysis. Neither source establishes the outcome for SpeechAI.

### E02 - Incremental value of acoustic filled-pause rules

Compare lexical-only, gap-acoustic-only and the combined implemented detector. Label RMS/ZCR positives that are breath, background noise, music or ordinary unrecognized speech. Predeclare matching tolerance, overlap policy and duplicate resolution. Primary endpoint: event macro-F1 over the intended filler types; report per-type precision/recall and count MAE. Tune any thresholds on development data only.

**Evidence link:** Acoustic feature experiments in PAPER_09 pp. 2-4 and feature ablations in PAPER_07 pp. 2-4 motivate input-specific comparison. They are not direct validation of SpeechAI's RMS/ZCR rule.

### E03 - Pause and repetition observability

Evaluate recognized-word gap pauses and transcript repetitions against independent timestamps and event labels. Separate adjacent word repetition from blocks and prolongations that the current rule cannot reliably observe. Report event F1, onset/offset error and count MAE. Test silence, leading/trailing gaps, missing word timestamps and ASR-normalized-away repetitions. Do not relabel all long pauses as clinical blocks.

**Evidence link:** PAPER_09 p. 2 explicitly excludes blocks for annotation compatibility; PAPER_12 pp. 2, 5 discusses ambiguity and coverage; PAPER_22 pp. 2-5 provides construct distinctions.

### E04 - Local acoustic regressor and label validity

Run two separate studies rather than blending their conclusions:

1. **Proxy prediction:** preserve the existing constructed targets, compare mean/linear/frozen-backbone/attention/fine-tuned configurations and report MAE/RMSE per target and source. This only tests how well the model learns those targets.
2. **Direct measurement:** obtain independent word counts, event counts and clarity/intelligibility ratings with a written rubric. Evaluate the same outputs against those references, accounting for the model's input span. A model cannot calculate reference-conditioned WER from audio alone; retain that distinction explicitly.

Primary endpoint must be selected before training. Use grouped held-out speakers/recordings and train-only scaler fitting. Correct full-recording targets attached to random/first-15-second crops before claiming whole-session count accuracy. Report multiple seeds with group-clustered intervals and error analysis.

**Evidence link:** PAPER_12 pp. 2-5 is the closest pretrained-backbone comparison; PAPER_05 pp. 2-4 supports direct annotations and external validation. PAPER_07/09 provide alternative acoustic methods, not interchangeable regression outcomes.

### E05 - Cross-corpus and task generalization

After data-rights/version checks, consider external English Boli recordings for evaluation or a leave-one-source-corpus-out protocol. Keep all material from a speaker, episode and parent recording in one partition; detect event-centered overlaps and augmentation relatives. Report source/task-specific errors and confidence intervals. For ambiguous or unsupported labels, report excluded coverage and reasons rather than silently dropping difficult examples.

**Evidence link:** PAPER_05 pp. 3-4 trains on SEP-28k and tests Boli; PAPER_12 p. 5 tests FluencyBank. Randomly splitting a concatenation of corpora, as in PAPER_09 p. 3, does not prove external-corpus generalization.

### E06 - Visual cues, missingness and temporal fusion

Validate face visibility, camera-facing proxy and upright-shoulder flags against a human-coded video rubric. Evaluate by camera angle, face/shoulder visibility, lighting and recording device. Correct or exclude hard-coded emotion and nominal defaults before interpretation. Test five-second word boundaries, overlapping pauses, empty frame windows and inconsistent whole-session versus timeline fillers with controlled fixtures.

Then compare speech-only feedback with speech plus observable video summaries using blinded human ratings and task success. Keep feature-level errors separate from overall communication usefulness. Report if a modality is unavailable rather than inventing a favorable value.

**Evidence link:** PAPER_19 pp. 4, 8-9 reports contextual associations, model error and uncertainty needs; PAPER_11 pp. 4-5 illustrates why detector mAP and expression accuracy must be separated. New expression training is a future module, not an experiment on an already implemented SpeechAI emotion model.

### E07 - Feedback appropriateness and participation

Have independent qualified reviewers rate factual consistency with source metrics, usefulness, scope, encouragement, uncertainty and potentially harmful or clinically overstated advice. Compare presets, current rule/API advice and approved content using the same session context. Track provider/version/prompt and failure/fallback source. Do not treat the LLM's self-rating as ground truth.

An eventual learner study should measure task participation, confidence/avoidance and usability as well as disfluencies, with an appropriate ethical protocol and predeclared adverse-response handling. A rise in voluntary stuttering need not indicate poorer participation. Do not recruit children or clinical populations without a justified specialist protocol.

**Evidence link:** PAPER_08 pp. 2-3 deliberately with holds AI therapeutic feedback; PAPER_18 p. 5 reports survey responses but lacks a clear denominator; PAPER_13 pp. 5-6 does not establish long-term benefit from rewards.

### E08 - End-to-end latency, resource use and failures

Measure browser-observed capture-to-result time, upload, queue wait, cold model load, audio conversion, ASR, feature extraction, acoustic inference, visual sampling, optional provider calls, persistence and polling/render delay. Use fixed devices/hardware and short/long clips; distinguish cold/warm runs and cloud-enabled/local-only paths. Report p50/p95, failure/timeout rate, CPU/RAM/VRAM, concurrent jobs and a complete RTF numerator/denominator.

The existing worker timings omit some lifecycle components. A three-second observation window can have fast inference without being zero-latency streaming. Make failure cases explicit: oversized/corrupt media, no audio, silence, no face, provider failures, process restart and missing database.

**Evidence link:** PAPER_09 p. 4 reports feature plus CPU/GPU model timings; PAPER_06 pp. 4-5 separates 200-ms DAF configuration from feedback response; PAPER_18 p. 5 reports request categories in seconds.

## 3. Shared reproducibility and statistical protocol

Before any experiment, preserve an immutable data/label manifest and model/config/checkpoint hashes, code revision, runtime environment, hardware and seeds. Resolve data rights and participant consent. Separate training, development/calibration and final test groups before preprocessing that can share examples. Keep augmentation, sampling/SMOTE, normalization and threshold selection within the allowed training/development boundary.

Select one primary endpoint per study and determine sample/group requirements from its variance and desired precision or power; this review does not invent a participant count. Use paired item-level comparisons with speaker/episode-clustered resampling as appropriate, report effect sizes and confidence intervals, and predeclare multiplicity handling. Correlation is not agreement and statistical significance is not clinical importance. Preserve failed runs, exclusions, missingness and per-item predictions where lawful.

## 4. What may appear in a future results section

| Evidence | Permissible interpretation | Not justified |
|---|---|---|
| Held-out label errors | Performance on the defined independent target/task | Clinical validity of an arbitrary proxy |
| Blinded feedback ratings | Appropriateness/usefulness under the rating protocol | Therapeutic efficacy without participant outcomes |
| Controlled learner study | Effect estimate for its population, intervention and follow-up | Universal benefit across ages/languages/disorders |
| Runtime experiment | Measured latency/resource cost on declared hardware | Streaming or scalability from async function names alone |
| Literature numbers | Author-reported contextual comparison | SpeechAI performance or superiority |

All proposed outcomes remain hypothetical until experiments are completed. No expected accuracy, improvement percentage, latency promise or result table is filled with invented values.
