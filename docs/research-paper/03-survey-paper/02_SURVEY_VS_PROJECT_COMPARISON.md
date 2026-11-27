# Survey versus implemented SpeechAI

Scope and status: the source is the supplied DOCX, not an available PDF. P identifiers refer to [extraction evidence](survey_extraction.json). Current source establishes implementation structure; it does not prove successful production execution. All 19 core chapters were compared, with chapter 19 used as an additional index. Prior documents remain unchanged.

## Comparison against each project-analysis chapter

The chapter names below link to the existing evidence base. This table records how the survey should be reconciled with each chapter rather than treating prior prose as infallible.

| Core chapter | Survey relation | Decision for a new paper |
|---|---|---|
| [00 Overview](../01-project-analysis/00_PROJECT_OVERVIEW.md) | Both concern practice and feedback; survey additionally promises real-time unified therapy | Describe implemented practice/analysis prototype; clinical benefit **NOT VERIFIED**. |
| [01 Problem/objectives](../01-project-analysis/01_PROBLEM_STATEMENT_AND_OBJECTIVES.md) | Survey P006-P014 gives broader access and integration motivations | Separate application objectives from a testable research hypothesis; do not infer improved skills from feature existence. |
| [02 Technology stack](../01-project-analysis/02_COMPLETE_TECHNOLOGY_STACK.md) | Survey names React, FastAPI, MongoDB, Whisper, Wav2Vec2, MFCC, BERT/RoBERTa, DeepFace | Only actual imported/invoked components are the implemented stack. React 19/Vite 8/TypeScript 6 and backend dependencies are documented there; no model version should be inferred from a survey family name. |
| [03 Architecture](../01-project-analysis/03_SYSTEM_ARCHITECTURE.md) | Fig. 1 proposes streaming gateway and parallel workers | Current HTTP upload/background task/poll design is different; use the current diagram in report 04. |
| [04 Frontend](../01-project-analysis/04_FRONTEND_ANALYSIS.md) | Survey client layer is abstract | Current recorder, result views, progress/history and polling are concrete; no server-streaming dashboard has been established. |
| [05 Backend/API](../01-project-analysis/05_BACKEND_AND_API_ANALYSIS.md) | Proposed sessions and independent streams differ from route handlers | Cite `analyze_speech`, video upload/status/report routes and job function, not hypothetical WebSocket APIs. |
| [06 Database/data](../01-project-analysis/06_DATABASE_AND_DATA_FLOW.md) | MongoDB persistence is shared concept | Explain actual document collections/history, job cache and upload-time identity rather than assuming a fully synchronized research dataset. |
| [07 Models/algorithms](../01-project-analysis/07_AI_MODELS_AND_ALGORITHMS.md) | Shared Whisper/Wav2Vec2 names hide major task differences | Distinguish pretrained Whisper base ASR, adapted Wav2Vec2 six-output proxy regression, rule scoring and external generation APIs. No BERT/DeepFace/MFCC branch in invoked paths. |
| [08 Speech pipeline](../01-project-analysis/08_SPEECH_PROCESSING_PIPELINE.md) | Survey gives normalized audio and parallel acoustic streams | Current code uses FFmpeg conversion, English transcription, heuristics and optional local scoring. Important correction: current audio duration fallback is 1.0 second, not a WAV-duration fallback. |
| [09 Features/modules](../01-project-analysis/09_MODULES_AND_FEATURES.md) | Survey focuses six evaluation dimensions | Practice, exercises, history and video exist to varying degrees; G/V inference and emotion recognition are not completed despite score fields. |
| [10 Methodology](../01-project-analysis/10_IMPLEMENTATION_METHODOLOGY.md) | Survey recommends speaker-independent data partitions | Current training uses row-random `train_test_split`; no speaker-disjoint generalization claim follows. |
| [11 Security/deployment](../01-project-analysis/11_SECURITY_AND_DEPLOYMENT.md) | Survey shows a logical gateway, not a verified secure deployment | Report bearer-token validation, ownership checks, uploads and process-local job limitations. A diagram is not evidence of transport security or production scalability. |
| [12 Testing/results](../01-project-analysis/12_TESTING_AND_EXISTING_RESULTS.md) | Survey explicitly has no end-to-end results | Preserve recorded training history and limited prior static/isolated checks with their scope; no literature benchmark becomes a project result. |
| [13 Evaluation plan](../01-project-analysis/13_PERFORMANCE_EVALUATION_PLAN.md) | Strong overlap with survey's WER, event metrics, rating agreement and timing proposals | Combine into a preregistered executable protocol; no retrospective assertion that it was conducted. |
| [14 Contributions/limits](../01-project-analysis/14_TECHNICAL_CONTRIBUTIONS_AND_LIMITATIONS.md) | Survey claims layered integration as contribution | Potential engineering contribution requires measured ablations and prior-art comparison; combination of common libraries alone establishes no novelty. |
| [15 Gaps/future](../01-project-analysis/15_RESEARCH_GAPS_AND_FUTURE_SCOPE.md) | Survey P117-P119 lists multilingual, personalized and longitudinal extensions | Treat these as future scope; prioritize validity and reproducibility before AR/VR or more inferred traits. |
| [16 Evidence matrix](../01-project-analysis/16_SOURCE_CODE_EVIDENCE_MATRIX.md) | Survey lacks exact code evidence | Use current function anchors in this report and [source_evidence_locations.json](source_evidence_locations.json). Current source takes precedence if prose disagrees. |
| [17 Readiness](../01-project-analysis/17_RESEARCH_PAPER_READINESS.md) | Both distinguish prototype from evidence-backed study | Implementation documentation is available; controlled evaluation and defensible outcomes remain missing. |
| [18 Master summary](../01-project-analysis/18_MASTER_PROJECT_SUMMARY.md) | Survey is a design precursor, not a definitive account of current software | Reuse motivation and protocol after correction; derive implementation claims from code and new experiments. |

## Component-by-component implementation boundary

| Component | Survey proposal | Actual source evidence | Status and implication |
|---|---|---|---|
| Browser capture | WebRTC capture feeding WebSocket client (Fig. 1) | `frontend/src/modules/video/hooks/useMediaRecorder.ts::useMediaRecorder`, `getUserMedia` near line 35 and recorder start near 151; `frontend/src/App.tsx` MediaRecorder near 787 | **Implemented recording**. Browser media APIs do not establish a peer-connection streaming gateway. |
| Data transport | Continuous audio/video/text streams | `frontend/src/modules/video/VideoAnalysisModule.tsx`, HTTP submission and status polling every 1,500 ms near line 96; `backend/video_module/router.py` upload/status routes | **Batch HTTP implemented**; WebSocket server transport **proposed**. |
| Session creation | Authorized session and ID before capture, synchronized chunks (P105) | Video route creates job/session after uploaded media; identity can fall back to anonymous | **Partial**, not the proposed pre-capture synchronized session protocol. |
| Scheduling | Independent parallel audio, visual and language workers | `backend/video_module/router.py` line 113 `asyncio.create_task`; `jobs.py::process_video_job` line 31 executes major synchronous stages | **Background coroutine implemented**, not a process pool, distributed queue or independent concurrent ML workers. Async syntax does not prevent blocking. |
| ASR | Whisper component | `backend/main.py::get_whisper_model` line 89 loads base; `analyze_speech` line 1527 sets English and word timestamps; video receives shared model | **Implemented pretrained local ASR**, not project-trained Whisper or verified regional adaptation. |
| Audio preparation | Normalized audio/acoustic features | Audio endpoint uses FFmpeg 16 kHz mono conversion; local dataset/inference peak-normalizes, resamples and crops/pads | **Implemented**, with different session lengths and definitions across branches. |
| Acoustic branch | Wav2Vec2 plus MFCC | `backend/ml_model/inference.py::SpeechScorerInference`; training/model/dataset code under `speech_scoring_model/` | **Partial conceptual match**: Wav2Vec2 base backbone with attention pooling and six-output regression. No invoked MFCC fusion branch. |
| Event detection | Disorder-aware disfluency/therapy measures | `backend/main.py::analyze_speech`; `backend/video_module/speech_features.py::extract_speech_features` line 173; word patterns, gaps and acoustic heuristics | **Heuristic/proxy detection implemented**, not validated clinical event classification or a type-localizing Stutter-Solver equivalent. |
| Reference speech accuracy | Pronunciation/ASR score P | Audio endpoint can compare target text using jiwer/sequence matching; video `scoring.py` line 49 maps Whisper log probability | **Text agreement / ASR-confidence proxies**. Neither is established phoneme-level pronunciation quality. |
| Grammar/vocabulary | BERT/RoBERTa language worker, G and V scores | No such invoked worker; video score fusion accepts G/V but job provides no trained producers | **Proposed / unpopulated**. Generic generated advice cannot establish independent grammar/vocabulary assessment. |
| Vision | MediaPipe, OpenCV and DeepFace | `backend/video_module/vision_features.py::aggregate_visual_session` line 163; sampled frames and face/pose landmarks | **Geometry implemented**; DeepFace classifier **not implemented in inspected path**. |
| Emotion | Appropriate-emotion score from classifier | Same file line 221 fixed neutral/happy distribution; `jobs.py` line 129 empty frame-emotion list; `scoring.py::compute_visual_scores` line 90 defaults `r_neg` to zero | **Placeholder**. E can equal 100 without expression inference, so it must not be reported as validated recognition or emotional appropriateness. |
| Fusion | Six calibrated dimensions, normalized weights | `scoring.py::compute_overall_scores` line 102 renormalizes defaults across non-None inputs | **Partial**. Weights are design constants; G/V absent; E placeholder; missing-feature defaults sometimes look like observed quality. |
| Feedback | Threshold advice, language advice, targeted coaching/therapy | Rule advice and externally generated content paths are documented in prior backend/model chapters | **Practice/advice implemented**, no demonstrated clinical therapy or evidence that advice improves learning. Optional score replacement can leave advice/counts based on an earlier scoring source. |
| Storage | Session scores/history in MongoDB | Backend MongoDB access and video job persistence (`jobs.py` after line 209) | **Implemented code path**, not an audited retention/consent/deletion lifecycle. Process-local job state is separate from durable documents. |
| Deployment | Gateway plus modular workers diagram | Single FastAPI app includes video router (`backend/main.py` line 69); local FFmpeg/model dependencies | **Local integrated service evidenced**; independently scaled deployment, bounded queues and failover **NOT VERIFIED**. |
| Evaluation | Human-rater MAE/RMSE; speaker-disjoint metrics; full latency | `speech_scoring_model/evaluate.py::run_evaluation` line 32 computes proxy-target metrics; supplied rows not guaranteed held out | **Evaluation code exists**, proposed human and end-to-end studies **not conducted/NOT VERIFIED**. |

## Three different score paths must not be conflated

1. **Audio heuristic score:** five components on a 0-10 scale: filler, repetitions, pauses, rate and Whisper log-probability clarity. Weights are 0.20/0.25/0.20/0.20/0.15. Raw counts and advice are transcript/rule-derived.
2. **Optional local audio regression:** `SpeechScorerInference.predict` estimates WPM, filler/stammer/pause counts, clarity and proxy WER from a maximum 15-second waveform. It applies different count/rate penalties to produce a composite. A valid local score may replace scores in the response while full-session counts/advice remain from the first path.
3. **Video score:** batch ASR and sampled landmark features feed 0-100 F/P/N/E; G/V remain unavailable. F is a four-way equal-weight score; P is log-probability normalization. Overall weights are renormalized across non-None entries. This is not the same mathematical model as either audio score.

A paper must state which path produced each result, model availability/fallback conditions, units and temporal extent. Never pool all three into one supposedly homogeneous assessment distribution without calibration.

## Data, training and result scope

Prior project analysis records 37,370 metadata rows: 4,712 UCLASS, 4,736 LibriStutter and 27,922 SEP-derived rows. These are project metadata counts, not independently verified unique speakers or clean clinical samples. Labels include generated/proxy values. Do not claim the survey evaluated all candidate corpora or that these targets are expert ratings.

Recorded 25-epoch training history has minimum validation loss 0.25959766175660554 at epoch 10. Prior analysis records per-target validation MAEs of about 13.431 WPM, 0.302 filler count, 0.413 stammer count, 0.391 pause count, 0.969 clarity and 0.116 proxy WER. These are historical artifact values with row-random validation and proxy targets. They are **not** newly reproduced results, speaker-independent test performance, clinical agreement or end-to-end quality. Scaling/aggregation definitions must accompany any retained loss value. The old survey's claim of no survey-owned end-to-end experiment remains true.

## Source-over-document correction

Current `backend/main.py::analyze_speech` estimates duration from first/last ASR segment bounds and assigns **1.0 second** when nonpositive (line 1581). Some previous project prose describes a WAV-duration fallback. That description must not be repeated as current implementation. The old documents are preserved; this is an explicit audit correction. The video feature path separately divides elapsed seconds by 60 (`speech_features.py` line 203), so this audio fallback issue must not be generalized to every duration calculation.

## Security and operational claims that the architecture cannot establish

The logical diagram does not demonstrate safe authentication or authorized data access. Current video identity parsing accepts bearer content without verifying the signature; job polling lacks an ownership check; anonymous fallback/shared anonymous paths and report retrieval need review. The application contains a hard-coded signing secret, whose value is deliberately not reproduced. These findings limit claims of secure personalized persistence; they do not imply a completed exploit or measured incident.

Synchronous model/FFmpeg work inside an asynchronous job, shared model access, cache-only status and no durable distributed queue limit confident scalability claims. Frame sampling at 5 fps is a configuration choice, not a measured processing rate. RTF excludes important user-visible time. No deployment scale, peak concurrency, privacy guarantee or latency SLO is established by this comparison.

## Recommended replacement framing

Describe SpeechAI as an implemented browser-based speech-practice and batch multimodal-feedback prototype with pretrained ASR, heuristic scoring, optional adapted acoustic regression, landmark-derived visual indicators and persisted history. Its research question should concern the reliability, calibration, robustness and usefulness of those specific outputs. Streaming, grammar/vocabulary inference, genuine expression classification, multilingual adaptation and clinical studies belong to future work until implemented and tested.
