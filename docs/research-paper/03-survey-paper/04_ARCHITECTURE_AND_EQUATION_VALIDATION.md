# Architecture and mathematical validation

The survey source is a DOCX; P identifiers reference [its extraction](survey_extraction.json). The single embedded architecture image was visually inspected. All 16 numbered equations are plaintext, so transcription below uses ASCII notation without implying restored typeset intent. Mathematical correctness, implementation correspondence and empirical validity are three separate questions.

## Proposed architecture recovered from Fig. 1

```mermaid
flowchart TD
    A[React capture client] --> B[WebRTC capture and WebSocket client]
    B --> C[Proposed FastAPI WebSocket gateway]
    C --> D[Audio stream worker]
    C --> E[Language worker]
    C --> F[Video worker]
    D --> G[Whisper]
    D --> H[Wav2Vec2 and MFCC]
    E --> I[BERT or RoBERTa]
    F --> J[MediaPipe OpenCV DeepFace]
    G --> K[Normalized fusion and scoring]
    H --> K
    I --> K
    J --> K
    K --> L[Scores and feedback]
    L --> M[MongoDB]
    M --> N[Dashboard]
```

This is a faithful conceptual paraphrase of the figure, not a code diagram. The image does not establish transcript-to-language routing, queue semantics, cross-stream clock alignment, deployment isolation, retry/backpressure policy or access control. P105-P106 proposes pre-capture sessions and independent workers. There is no evidence that drawing these blocks made them deployed components.

## Actual implemented request paths

```mermaid
flowchart TD
    A[Browser MediaRecorder] --> B[Completed recording or selected file]
    B --> C[Multipart HTTP upload]
    C --> D{Endpoint}
    D --> E[Speech endpoint]
    E --> F[FFmpeg 16 kHz mono]
    F --> G[Whisper base English ASR]
    G --> H[Transcript rules and five-component score]
    F --> I[Optional Wav2Vec2 proxy regression]
    I --> J[Conditional score replacement]
    H --> J
    J --> K[Response and persisted practice history]
    D --> L[Video upload route and process-local job]
    L --> M[Background coroutine]
    M --> N[Sequential media and ASR stages]
    N --> O[Sampled face and pose landmarks]
    O --> P[Five-second summaries and partial fusion]
    P --> Q[MongoDB video session and job status]
    Q --> R[HTTP polling every 1.5 seconds]
    R --> S[Results dashboard]
```

Evidence: `frontend/src/modules/video/hooks/useMediaRecorder.ts`, `VideoAnalysisModule.tsx`; `backend/main.py::analyze_speech`; `backend/video_module/router.py`; `jobs.py::process_video_job`; `speech_features.py`; `vision_features.py`; `scoring.py`. Source line anchors are recorded in [source_evidence_locations.json](source_evidence_locations.json).

The figure above summarizes alternatives, not a guarantee that every branch executes on every request. Local scoring is optional and may fail/fall back. Video is not the same model path as the local audio scorer. `asyncio.create_task` schedules a coroutine within the service; synchronous FFmpeg/ASR/vision stages are not independent distributed workers. Shared Whisper acquisition can occur before the upload response. There is no verified server WebSocket route, BERT/RoBERTa language pipeline, MFCC fusion or DeepFace inference in the inspected paths.

## Equation-by-equation audit

| Eq.; source | Manuscript expression, normalized typography | Mathematical validity / necessary condition | Actual correspondence and verdict |
|---|---|---|---|
| 1; P058 | `S = w^T F + w_m P + w_m G + w_v V + w_n N + w_e E; sum(w_i)=1` | Ambiguous `w^T F` and repeated `w_m` make six distinct component weights unclear. Intended scalar sum needs six defined weights, common scale, nonnegative weights and explicit missingness. | Video `compute_overall_scores` implements a six-key weighted sum with availability renormalization, not this exact malformed notation. Audio is a different five-component score. **Rewrite notation; partial implementation.** |
| 2; P060 | `R_filler = 100*N_filler/N_words` | Valid events per 100 words if denominator positive and token/event definitions fixed. Percent interpretation assumes comparable counting units. | `compute_speech_scores` uses `max(1, word_count)` and this density. Guard avoids division by zero but does not make empty speech informative. **Implemented in video with guard.** |
| 3; P061 | `S_filler = max(0,100*(1-R_filler/R_ref))` | Valid monotone penalty with `R_ref>0`, nonnegative rate. Range upper bound depends on nonnegative inputs; generic formula lacks explicit upper clamp. Threshold is a design choice. | Video additionally clamps to 100 with reference 4 events/100 words. Audio uses different count-to-word penalties. **Video correspondence; calibration unverified.** |
| 4; P063-P064 | `R_speech = 60*N_words/T_speech` | **Unit error:** this yields WPM only when time is seconds; P064 explicitly says minutes. For minutes use `N_words/T_minutes`. | Video converts seconds to minutes then divides words by minutes. Audio uses segment-span seconds and factor 60, with a 1-second nonpositive fallback. **Correct code units, incorrect manuscript definition.** |
| 5; P080 | `WER=(S+D+I)/N` | Standard reference-word error fraction for nonempty reference; can exceed 1 due to insertions. A percentage requires multiplication by 100. Specify token normalization and empty-reference policy. | Audio target-text path uses jiwer when available and related text matching; video P is not WER; regression target named WER is a proxy. **Partial/reference-dependent; not pronunciation validation.** |
| 6; P082 | `Accuracy=(TP+TN)/(TP+TN+FP+FN)` | Correct binary accuracy for nonzero total. Multiclass class averaging and imbalance need separate specification. | No implemented end-to-end SpeechAI event/FER test with these ground-truth counts is established. **Proposed evaluation, not runtime scoring.** |
| 7; P083 | `Precision=TP/(TP+FP)` | Correct with a defined positive class; zero-positive prediction policy needed. | No verified clinical/event classification confusion matrix for deployed output. **Proposed evaluation.** |
| 8; P084 | `Recall=TP/(TP+FN)` | Correct; zero-positive reference policy needed. | Same limitation; transcript repetition counts do not supply TP/FN without annotations. **Proposed evaluation.** |
| 9; P085 | `F1=2*Precision*Recall/(Precision+Recall)` | Correct when denominator nonzero; define macro/micro/weighted averaging and zero case. | Not a measured SpeechAI classification result. Do not confuse symbol F1 with fluency dimension F. **Proposed evaluation.** |
| 10; P089 | `MAE=(1/N)*sum(abs(S_AI-S_human))` | Correct paired-reference metric, equal units and valid references required. Each score component needs its own target definition. | `evaluate.py::run_evaluation` computes MAE against supplied proxy metadata, not independently collected human ratings. **Algebra implemented with different target semantics.** |
| 11; P090 | `RMSE=sqrt((1/N)*sum((S_AI-S_human)^2))` | Correct; more sensitive to large errors; scale-specific, not a percentage accuracy. | Evaluation code has RMSE for predicted parameters versus supplied labels; no enforced independent human holdout. **Metric implementation exists; proposed human validation absent.** |
| 12; P094 | `L_total=t_feedback-t_input` | Valid elapsed time only with clear event boundaries and compatible clocks. Streaming first-result delay and batch completion latency are different outcomes. | No verified client-input-to-visible-feedback instrumentation. Worker timing excludes multiple stages. **Not implemented as claimed end-to-end measure.** |
| 13; P096 | `RTF=T_processing/T_audio` | Valid ratio with positive audio duration and stated included stages. RTF<1 does not prove live responsiveness or low observation delay. | `jobs.py` lines 185-186 records worker elapsed time over duration. It excludes upload, pre-worker wait/model acquisition, polling/rendering, and later DB writes/cleanup. **Partial scoped runtime metric.** |
| 14; P107 | `x_norm=100*(x-x_min)/(x_max-x_min)` | Requires `x_max>x_min`; outside-range values exceed 0-100 without clipping. Positive/negative quality direction and development-only fitted bounds must be specified. | Video P uses a clipped fixed-range log-probability mapping. Local `ParameterScaler` uses z-scores, not min-max. No universal learned six-dimension min-max calibrator. **Limited correspondence only.** |
| 15; P110 | `R_pause=T_pause/T_session` | Dimensionless when units agree and session duration positive. Requires nonoverlapping pause intervals and explicit leading/trailing silence rules. | `speech_features.py::extract_speech_features` uses detected gaps/session duration; interpretation depends on ASR timing and chosen silence threshold. **Implemented proxy; no clinical pause validation.** |
| 16; P112 | `F=w1*S_filler+w2*S_pause+w3*S_repeat+w4*S_rate` | Convex score only with common scale, nonnegative weights summing to 1. Thresholds/weights require empirical calibration. | Video `compute_speech_scores` uses four weights of 0.25. Audio scoring has five terms and different penalties. **Implemented for video only, not one universal project formula.** |

### Corrected notation for describing current video fusion

For an available set `A={i: score_i is not None}`, code conceptually uses `w'_i=w_i/sum_{j in A}(w_j)` and `S=sum_{i in A}(w'_i*score_i)`. In code the renormalized weights are rounded to four decimal places, then S to one decimal place; therefore the conceptual exact convex-sum identity can differ by small rounding amounts.

Default weights in `backend/video_module/config.py` are F=0.30, P=0.15, N=0.25, E=0.10, G=0.10 and V=0.10. With only F/P/N/E marked available, their effective weights are 0.375/0.1875/0.3125/0.125. With F/P alone they are approximately 0.6667/0.3333. Thus sessions with different availability have different score meanings even if reported on the same 0-100 scale. All missing returns 0.0 with an unavailable list, rather than an explicitly unavailable overall value.

A scientifically safer availability policy would require an observed, quality-qualified signal, not merely a numeric non-None value. That is a recommendation, **not a source-code change made in this task**.

## Verified implementation equations and mismatches

### Video components

`config.py` defines filler reference 4/100 words, repeat reference 2/100 words, pause fraction reference 0.25, camera-facing reference 0.70, head-motion reference 0.06 and negative-emotion reference 0.40. Task-specific WPM bands include free talk 120-150, interview 110-140 and presentation 125-155. These are constants, not validated population norms.

Video rate scoring is 100 inside its band, otherwise decreases by 1.5 points per WPM below or 1.2 above. Video P is `clip_0_100(100*(mean_logprob+1.5)/1.5)`, an ASR-confidence proxy. For sufficiently present face detections, N uses 0.40 camera-facing + 0.30 head stability + 0.30 posture. Without posture, code uses 0.55/0.45 for the first two, which is a chosen replacement weighting rather than exact 0.40/0.30 renormalization. Camera-facing geometry is not measured eye contact with an audience.

When face presence is below 0.50, N/E become None. Otherwise E is based on `r_neg`, which defaults to zero; actual emotion aggregation is fixed and no trained expression model is invoked. Hence mathematical availability handling exists but does not deliver the manuscript's promise that missing modalities are never fabricated. Other window defaults, including favorable camera/head values on empty visual data, need explicit validity masking.

### Audio heuristic versus adapted local scorer

In `backend/main.py::analyze_speech`, with N words and counts f/r/p, the 0-10 scores use `clip(10-40*f/N)`, `clip(10-50*r/N)` and `clip(10-60*p/N)`. WPM within 120-150 gets 10; outside penalties divide distance by 12 below or 15 above. Clarity is `clip(10*(avg_logprob+1))`. Composite weights are 0.20 filler + 0.25 repetitions + 0.20 pause + 0.20 rate + 0.15 clarity. Pause here is a count-based penalty, not Equation 15's duration fraction.

`backend/ml_model/inference.py::SpeechScorerInference.predict` instead penalizes estimated counts by 1.5, 2.0 and 1.2 respectively, and uses rate denominators 10/12. Its six outputs include proxy WER, but WER is not a composite term. Local input is at most 15 seconds while rule counts can span the full recording. The optional substitution of scores does not recompute all returned counts and prior advice, so explanatory consistency is not guaranteed.

`ParameterScaler` in `speech_scoring_model/dataset.py` transforms targets as `(y-mean)/std` and reverses this scaling with output constraints. This is z-score target scaling, not Equation 14. Training's random row partition does not satisfy survey P076's proposed speaker-independent protocol.

## Deterministic checks performed in this audit

[validate_scoring_evidence.py](validate_scoring_evidence.py) extracts actual pure scoring functions and literal configuration via Python AST. It does not import the application, create its temporary media directory, access a database, download models or change source. Run from the repository with `python research-paper/03-survey-paper/validate_scoring_evidence.py`. [Saved results](scoring_validation_results.json) include the hashes of the exact scoring/configuration files.

| Synthetic check | Observed arithmetic result | Meaning |
|---|---|---|
| 100 words, 4 fillers, 2 repeats, pause fraction .25, WPM 135, log probability -.5 | F=25.0; P=66.7; filler/pause/repeat terms zero, rate 100 | Confirms threshold and four-term arithmetic; no patient/sample was tested. |
| Face ratio .8, camera ratio .7, motion 0, posture 1, no `r_neg` provided | N=100.0 and E=100.0 | Confirms favorable emotion default without classifier evidence. |
| Face ratio .49 | N/E unavailable | Confirms explicit low-face-presence branch. |
| F=P=50, N absent, E=100 versus E absent | Overall 59.1 versus 50.0 | Default emotion can increase an otherwise equal score; this is a counterexample fixture, not estimated bias in real users. |
| Every score missing | Overall 0.0 | Confirms behavior; zero should not be interpreted as measured poor performance. |

Five isolated checks passed. They validate arithmetic and branch behavior only, **not** model quality, clinical efficacy, endpoint integration, latency or security. The unit error can also be demonstrated algebraically: 120 words in 60 seconds yields 120 WPM with Equation 4; inserting 1 minute as P064 specifies yields 7,200, showing the erroneous factor of 60.

## Measurement and architectural conclusions

Whisper confidence is not phonetic correctness; a text match is not acoustic articulation; facial geometry is not psychological state; weighted scores are not calibrated severity. A local regression loss on proxy targets does not validate human-score MAE. Frame extraction configured at 5 fps is not a throughput measurement. RTF measured before persistence/cleanup is not client-visible end-to-end latency. These distinctions should appear in methods, results and limitations, not just a footnote.

Retain corrected equations as definitions only when the new experiment actually uses them. For current methods, state the three score paths separately and disclose constants, missingness and rounding. For future streaming architecture, provide a separate explicitly proposed diagram rather than placing its components in the implemented-system figure.
