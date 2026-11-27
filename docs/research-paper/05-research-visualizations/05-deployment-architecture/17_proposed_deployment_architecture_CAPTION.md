# Detailed proposed deployment architecture

Proposed SpeechAI deployment connecting a browser client and authenticated WebSocket/REST gateway to a FastAPI AI server, multimodal pipelines, scoring, feedback and MongoDB Atlas persistence. The acoustic branch reuses the optional pretrained Wav2Vec2-base backbone with project attentive pooling and a 256-128-6 regression head. Speech, visual geometry and proposed language/expression branches feed session-aware fusion and scoring. Model weights/scalers are versioned separately from session-result persistence. Feedback returns through the API/gateway, and historical records are accessed through the API.

**Legend:** [I] means a source-backed component, not independently verified production execution; [P] means proposed deployment/functionality; [I/P] combines an implemented core with planned extensions. Dashed orange borders/arrows denote proposed infrastructure or integration. The purple dashed route explicitly feeds ASR text into the proposed language pipeline. Expression inference consumes sampled frames independently of landmark geometry.

**Evidence boundary:** The actual application currently uses completed-recording HTTP upload and video polling. WebSocket streaming, independent distributed workers, synchronized language processing and Atlas-hosted deployment are NOT VERIFIED. BERT/RoBERTa and DeepFace are candidates, not selected or implemented assessment models. Existing emotion values are placeholders; G/V inference is unpopulated. The ML model's wer output is a proxy rather than reference-conditioned ASR WER. The schematic proposes consistent scoring and provenance handling; it does not assert that current audio and video scores are already calibrated to one standard.

The proposed request/identity/ownership controls, retention policy, backpressure, artifact validation and quality masks are design requirements, not claims of completed security or clinical validation. The bounded queue is independent of the current process-local coroutine implementation. MongoDB-backed data paths exist; Atlas hosting is proposed without reading or exposing connection strings. No actual deployment, application modification, model training or manuscript rewrite occurs in this task.

## Source traceability

- `frontend/src/modules/video/hooks/useMediaRecorder.ts`: browser capture.
- `frontend/src/modules/video/VideoAnalysisModule.tsx`: existing upload/result polling.
- `backend/main.py::get_whisper_model` and `analyze_speech`: ASR, speech rules and optional model-scoring path.
- `backend/ml_model/inference.py::SpeechScorerInference`: deployed local scoring adapter.
- `speech_scoring_model/model.py::AttentivePooling` and `Wav2Vec2SpeechScorer`, plus `config.py`: acoustic model structure.
- `backend/video_module/vision_features.py`, `jobs.py`, `scoring.py`: visual geometry, current background processing and partial fusion.
- `research-paper/03-survey-paper/04_ARCHITECTURE_AND_EQUATION_VALIDATION.md`: proposal versus implementation boundary.
- `research-paper/01-project-analysis/03_SYSTEM_ARCHITECTURE.md`: current topology and deployment limits.

## Files and reproduction

PNG: 300 DPI; vector PDF and editable SVG; editable Mermaid specification in the sibling `.mmd`. Canvas: 180 mm x 250 mm for a detailed full-page figure. Use a simplified companion diagram if reduced to an 84 mm column; reducing this detailed page to column width makes text too small.

Reproduce: `python research-paper/05-research-visualizations/data/draw_proposed_deployment.py`. Node metadata and layout checks are saved in the Stage 5 data directory. The final Springer manuscript and earlier analyses remain unchanged.
