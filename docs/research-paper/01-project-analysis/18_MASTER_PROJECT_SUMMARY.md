> Repository audit: 12 November 2026. Evidence is the current working tree, including pre-existing uncommitted changes. **Implemented** means a source path exists; it does not establish successful execution or clinical validity. **Partial** means a material behavior is missing or provisional. **Planned** means documentation/proposal only. **NOT VERIFIED** means evidence is insufficient. No secrets or personal records were inspected or reproduced. All paths below are repository-relative.

# Master project summary

SpeechAI is a React/TypeScript/Vite application backed by a single FastAPI service and MongoDB. Its implemented workflows are batch speech practice/analysis, guided exercises, generated text/reference playback, historical analytics and audiovisual presentation feedback. The implementation uses pretrained Whisper base, MediaPipe face/pose assets, browser BlazeFace, explicit rules and an optional project regression head on pretrained Wav2Vec2.

## Findings that should control the paper

| Topic | Evidence-based conclusion |
|---|---|
| Research framing | Integrated speech/communication coaching prototype; clinical diagnosis/efficacy unverified |
| Architecture | Video router is included in the main API; not the separate service proposed in old plans |
| Speech measures | WPM, transcript fillers/repetitions, timestamp pauses, logprob clarity proxy, optional reference WER |
| Acoustic learning | Six-output head, attentive pooling, fine-tuning code, local checkpoint and history; no verified inference run here |
| Targets | Multiple heuristic/vote-derived targets; proxy WER is not true WER |
| Data | 37,370 metadata rows, all referenced paths present locally; provenance/rights/leakage need review |
| Recorded result | 25 history epochs; minimum validation loss 0.25959766175660554 at epoch 10; not held-out test evidence |
| Video | Landmark facing/head/shoulder proxies and five-second rule fusion |
| Partial dimensions | Hard-coded emotion; G/V unpopulated; missingness/defaults can inflate apparent measurements |
| Scoring | Three score definitions; audio may mix crop model scores, full-session counts and heuristic recommendations |
| Security | Main HMAC exists; video identity verification/ownership and report access need correction |
| Runtime | Async orchestration includes blocking work; no durable queue, load benchmark or deployment proof |
| Audit verification | 41 Python files parsed; seven existing assertions passed under an isolated harness |

## Method description suitable for adaptation

?The prototype captures browser audio/video, standardizes audio to 16 kHz mono, transcribes it using pretrained Whisper, derives transcript/timing and visual-landmark indicators, and returns weighted scores with practice feedback. An optional Wav2Vec2-based multi-output regressor supplies an alternative speech score. Session records support historical visualization. Construct validity, generalization and user benefit require independent evaluation.?

This wording states implementation, not novelty or validated therapeutic results. Describe attention/head architecture and dataset-label derivations explicitly in the methods section; report hard-coded dimensions as limitations rather than inferred model outputs.

## Evidence and next steps

Documents 00?11 support introduction/system/methods drafting; 12 preserves the limited existing evidence; 13 defines proposed experiments; 14?15 cover candidate contributions and gaps; 16 contains claim traceability and source inventory; 17 states submission readiness. Start with [19_INDEX_AND_OUTSTANDING_RESEARCH_TASKS.md](19_INDEX_AND_OUTSTANDING_RESEARCH_TASKS.md) for navigation and the prioritized work list.

Before empirical submission: establish dataset rights/semantics; fix invalid measurement/access behavior; freeze grouped splits; reproduce a pinned run; evaluate independent targets and baselines with uncertainty; complete ethics/user-study and literature work appropriate to the chosen paper. There are no invented participant outcomes, benchmark gains or performance promises in this package.
