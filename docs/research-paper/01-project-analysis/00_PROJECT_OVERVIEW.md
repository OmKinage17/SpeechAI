> Repository audit: 12 November 2026. Evidence is the current working tree, including pre-existing uncommitted changes. **Implemented** means a source path exists; it does not establish successful execution or clinical validity. **Partial** means a material behavior is missing or provisional. **Planned** means documentation/proposal only. **NOT VERIFIED** means evidence is insufficient. No secrets or personal records were inspected or reproduced. All paths below are repository-relative.

# SpeechAI project overview

SpeechAI implements a browser-based speech practice and communication coaching prototype. Users record speech, optionally compare it with a target passage, inspect fluency indicators, receive exercises and feedback, and review historical sessions. A second workflow records audiovisual presentations and combines speech and landmark-derived visual indicators. The local scoring pipeline adds a trainable regression head to a pretrained acoustic backbone.

The defensible application scope is **automated practice feedback using proxy measurements**, rather than diagnosis or demonstrated therapy efficacy. The names ?pathologist,? ?clinical,? ?mastery,? and ?pronunciation? occur in code and UI but do not establish validated clinical constructs.

| Area | Implementation evidence | Status |
|---|---|---|
| Audio practice, exercises, reports | `backend/main.py::analyze_speech`, `seed_exercises`, `get_user_reports`; `frontend/src/App.tsx::App` | Implemented; end-to-end runtime NOT VERIFIED |
| Video speech and visual analysis | `backend/video_module/jobs.py::process_video_job` | Implemented, with material partial dimensions |
| Six-output local scorer | `speech_scoring_model/model.py::Wav2Vec2SpeechScorer`; `backend/ml_model/service.py::get_scorer_instance` | Architecture, training code, checkpoint and history present; inference NOT VERIFIED |
| Emotion recognition | `backend/video_module/vision_features.py::aggregate_visual_session` | Partial placeholder: fixed distribution |
| Grammar/vocabulary dimensions | `backend/video_module/scoring.py::compute_overall_scores` | Planned/unpopulated; G and V default to unavailable |
| Clinical efficacy, accent fairness, deployment | No controlled study or deployment evidence located | NOT VERIFIED |

## Repository organization

| Directory or artifact | Responsibility |
|---|---|
| `frontend/src/App.tsx` | Main dashboard, audio recorder, exercises, authentication and reference playback |
| `frontend/src/modules/video/` | Capture, setup, configuration, processing, video reports and charts |
| `backend/main.py` | FastAPI application, MongoDB access, authentication, speech processing, analytics and external generation |
| `backend/audio_utils.py` | FFmpeg audio conversion |
| `backend/video_module/` | Video router, job cache, media extraction, landmark features, scoring and fusion |
| `backend/ml_model/` | Backend-local inference/model adapter; overlaps training package |
| `speech_scoring_model/` | Dataset construction, training, evaluation, export and alternative inference adapter |
| `backend/tests/`, `backend/run_all_tests.py` | Assertion tests and dependency-sensitive integration scripts |
| `dataset/` | Archive copies, annotations and unified metadata; ignored by Git |
| `checkpoints/` | Local checkpoint, scaler, history and loss image; ignored by Git |
| `docs/`, root Markdown | Historical design and implementation descriptions, requiring cross-checking |
| `temp_audio/`, backend temporary directories | Transient media, contents excluded |

`SPEECHAI_COMPLETE_DOCUMENTATION.md` was not found. `PROJECT_OVERVIEW.md`, `RESEARCH_IMPLEMENTATION_DOCUMENTATION.md`, planning Markdown, the video DOCX plan and model README were inspected instead. A complete source inventory and documentation discrepancy table appear in [16_SOURCE_CODE_EVIDENCE_MATRIX.md](16_SOURCE_CODE_EVIDENCE_MATRIX.md).

Local artifact inventory establishes 37,370 unified metadata rows and a 379,688,882-byte checkpoint. Neither proves dataset licensing, checkpoint provenance or deployment availability. See documents 07 and 12 for qualifications.
