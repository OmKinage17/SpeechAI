# Actual SpeechAI processing workflow

Browser recording and HTTP upload; FFmpeg conversion and video frame sampling; Whisper transcription/rules, optional Wav2Vec2 regression on the audio endpoint, and MediaPipe geometry on the video path; path-specific scoring; recommendations; MongoDB-backed session history and results display.

This summarizes separate audio/video paths, not execution of every component on every request. Video uses its own background coroutine and feature aggregation, with HTTP status polling. The local acoustic regressor is optional on the audio path. Learned wer and clarity are proxies. The diagram does not claim live cross-modal synchronization or clinical evaluation. Persistence/display is a logical final stage, not a strict transaction-order guarantee. Fixed emotion outputs and unpopulated grammar/vocabulary are not presented as trained models.

Sources: backend/main.py::analyze_speech; backend/ml_model/service.py; backend/ml_model/inference.py::SpeechScorerInference; backend/video_module/jobs.py::process_video_job; speech_features.py; vision_features.py; scoring.py; frontend/src/modules/video/VideoAnalysisModule.tsx.

PNG 300 DPI, vector PDF, editable SVG. Reproduction script: data/draw_processing_workflow.py. Application and manuscript unchanged.
