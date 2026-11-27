> Repository audit: 12 November 2026. Evidence is the current working tree, including pre-existing uncommitted changes. **Implemented** means a source path exists; it does not establish successful execution or clinical validity. **Partial** means a material behavior is missing or provisional. **Planned** means documentation/proposal only. **NOT VERIFIED** means evidence is insufficient. No secrets or personal records were inspected or reproduced. All paths below are repository-relative.

# Modules and feature status

Current UI calls audio Module 1 and video Module 2; historical plans use other numbering. Use functional names in the paper.

| Feature | Status | Evidence / limit |
|---|---|---|
| Batch audio capture and submission | Implemented | `App::startRecording`, `submitAudio`; browser runtime NOT VERIFIED |
| Target-text practice/WER/highlighting | Implemented proxy | `analyze_speech`, `align_words`; not phonetic scoring |
| Fillers/repetition/pauses/WPM | Implemented proxies | `main.py`, `video_module/speech_features.py` |
| Acoustic filled pauses | Implemented heuristic | RMS/ZCR inter-word gap detection |
| Local six-output scorer | Code and artifacts present; runtime NOT VERIFIED | `backend/ml_model/`, `speech_scoring_model/`, `checkpoints/` |
| Numeric model score selection | Implemented | `analyze_speech`, score_source field |
| Generated practice text | Implemented provider/fallback orchestration | `generate_practice_text`; external success NOT VERIFIED |
| Short advice and recommendations | Implemented | Local templates, providers, exercise condition parser |
| TTS/playback | Implemented | `generate_tts`, frontend playback; runtime NOT VERIFIED |
| Auth/dashboard/streak | Implemented with limitations | Crypto helpers, analytics defaults, report access weaknesses |
| Video capture/overlay | Implemented | `useMediaRecorder`, `RecorderPanel`, `useFaceTracking` |
| Facing/head/shoulder indicators | Implemented proxies | `vision_features.py`; uncalibrated |
| Five-second flags | Implemented rules | `windows.py`; boundaries and defaults need validation |
| Video status/history/delete | Partial security/reliability | Public polling, spoofable identity, stale cache after DB delete |
| Emotion recognition | Partial placeholder | Fixed distribution, no model |
| Grammar/vocabulary | Planned/unpopulated | G/V weights/schema only |
| Server live streaming | Planned | Batch HTTP upload/polling only |
| Clinical diagnosis/effectiveness | NOT VERIFIED | No clinical study or validated decision model |
| Production deployment | NOT VERIFIED | No supporting deployment artifacts |

`seed_exercises` implements seven drills: Silent Pause, Slow-Rate Reading, Sentence Chunking, Metronome-Paced Reading, Timed Reading Challenge, Articulation and Advanced Impromptu Speaking. Recommendations compare stored threshold strings, not learned treatment personalization. They are computed before model-score replacement.

Server rate bands include free_talk/interview/custom_topic/paragraph/presentation; the current configuration UI exposes free_talk/interview/custom_topic. A declared server option does not prove a visible workflow. Pause/resume is not implemented despite a fixed `isPaused` state in the recorder hook. No clinician role or patient management workflow was located.
