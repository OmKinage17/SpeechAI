> Repository audit: 12 November 2026. Evidence is the current working tree, including pre-existing uncommitted changes. **Implemented** means a source path exists; it does not establish successful execution or clinical validity. **Partial** means a material behavior is missing or provisional. **Planned** means documentation/proposal only. **NOT VERIFIED** means evidence is insufficient. No secrets or personal records were inspected or reproduced. All paths below are repository-relative.

# Problem statement and objectives

## Implemented problem

The application addresses the engineering problem of turning a short browser recording into interpretable practice feedback across speech fluency, target-text agreement and presentation behavior. It unifies capture, transcription, proxy feature extraction, scoring, recommendations and longitudinal display. This framing follows executable pathways in `backend/main.py::analyze_speech`, `compute_user_analytics` and `backend/video_module/jobs.py::process_video_job`.

A research question supported by the implementation is: **How accurately and consistently can an integrated pretrained-ASR, rule-based feature and local acoustic-regression pipeline estimate annotated speech indicators and produce useful communication feedback under realistic recording conditions?** This is a proposed question, not an answered empirical finding.

## Objectives and observable acceptance evidence

| Objective | Source mechanism | Research acceptance criterion, proposed |
|---|---|---|
| Accessible practice capture | `App::startRecording`, `useMediaRecorder` | Successful completion across a documented browser/device matrix |
| Quantify speech behavior | `analyze_speech`, `extract_speech_features` | Agreement with independently annotated word/event timings |
| Compare read speech with text | `jiwer.wer`, `align_words` | Transcript WER and mismatch accuracy, separated from phoneme accuracy |
| Produce local scores | `Wav2Vec2SpeechScorer`, `SpeechScorerInference.predict` | Held-out errors against defensible targets and human ratings |
| Add visual presentation indicators | `analyze_frame`, `aggregate_visual_session` | Agreement with annotated face visibility, facing and posture |
| Provide actionable practice | `evaluate_condition`, `generate_multimodal_feedback` | Blinded usefulness and correctness ratings |
| Track sessions | `get_user_reports`, `compute_user_analytics` | Correct aggregates on controlled fixtures |

## Use cases and scope

A guest or registered learner can record free speech, read generated/preset/custom content, run exercise drills, obtain feedback and inspect history. A presenter can record a webcam session and review speech and visual summaries. Researchers can construct proxy targets and train the six-output scorer. There is no implemented clinician-role access layer, clinical case management, verified diagnosis, controlled therapeutic intervention, phoneme forced alignment or continuous server-side live transcription.

Indian English is a target context in planning documents and the browser uses `en-IN` for live recognition. Backend Whisper requests `language="en"`. Accent-specific accuracy, clinical population suitability and multilingual evaluation are NOT VERIFIED. A literature-supported motivation, needs assessment, inclusion criteria and intended user age range remain author-supplied research work.
