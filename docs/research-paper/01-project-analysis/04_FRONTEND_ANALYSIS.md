> Repository audit: 12 November 2026. Evidence is the current working tree, including pre-existing uncommitted changes. **Implemented** means a source path exists; it does not establish successful execution or clinical validity. **Partial** means a material behavior is missing or provisional. **Planned** means documentation/proposal only. **NOT VERIFIED** means evidence is insufficient. No secrets or personal records were inspected or reproduced. All paths below are repository-relative.

# Frontend analysis

## Screens and workflows

`frontend/src/main.tsx` mounts `App`; `App.tsx::App` owns a tab union `dashboard | fluency | video | exercises`. URL query/path/hash values can initialize a tab; a routing library is not declared. Dashboard shows history, streaks and derived analytics; the fluency tab records audio and renders results; exercises expose difficulty/presets/custom/generated text; video delegates to `VideoAnalysisModule`. Login/register use a modal and fetch requests.

| Screen/component | Exact source under `frontend/src/` | Responsibility |
|---|---|---|
| Main application | `App.tsx::App` | Navigation, dashboard, audio capture, exercise detail and authentication |
| Video coordinator | `modules/video/VideoAnalysisModule.tsx::VideoAnalysisModule` | setup ? config ? record ? processing ? results; practice/history tabs |
| Setup | `modules/video/components/SetupCheck.tsx::SetupCheck` | Camera/microphone preview and readiness UI |
| Configuration | `modules/video/components/ModuleConfigPanel.tsx::ModuleConfigPanel` | free_talk/interview/custom_topic and generated topic text |
| Recorder | `modules/video/components/RecorderPanel.tsx::RecorderPanel` | Countdown, recording, retake, preview, live transcript and face overlay |
| Processing | `modules/video/components/ProcessingView.tsx::ProcessingView` | Stage-based progress presentation |
| Results | `modules/video/components/ScoreOverview.tsx::ScoreOverview` | Overall and dimension visualizations |
| Speech metrics | `modules/video/components/SpeechDetailedMetrics.tsx::SpeechDetailedMetrics` | Speech fields, fillers and derived display metrics |
| Text agreement | `modules/video/components/PronunciationHighlight.tsx::PronunciationHighlight` | Client text highlighting, not acoustic phoneme scoring |
| Timeline | `modules/video/components/FusionTimeline.tsx::FusionTimeline` | Window charts and cross-modal flags |
| Emotion | `modules/video/components/EmotionBreakdown.tsx::EmotionBreakdown` | Renders supplied distribution; backend values are placeholders |
| Advice | `modules/video/components/FeedbackList.tsx::FeedbackList` | Categorized feedback and warnings |
| History | `modules/video/components/VideoHistory.tsx::VideoHistory` | Prior report selection and deletion |

## State, transport and browser inference

State uses React `useState`, `useRef`, `useEffect`, `useMemo` and `useCallback`, rather than Redux or a server-state library. Main audio states include idle/recording/processing/success/error. Recording blobs and playback elements are held in refs; auth user/token persist in localStorage. Backend history supplies durable session data. Typed interfaces in `App.tsx` and `modules/video/types.ts` are compile-time descriptions, not runtime validation.

`App::startRecording` requests microphone access, constructs MediaRecorder (audio/webm with fallback), collects chunks, and calls `submitAudio` after stop. Target text and exercise metadata are multipart fields. `stopRecording` releases stream tracks. Browser SpeechRecognition uses `en-IN` for interim display, while server results come from Whisper. Live text therefore cannot be treated as the final measurement stream.

`useMediaRecorder` requests approximately 640?480 user-facing video and audio, chooses supported WebM/MP4 codecs, accumulates one-second chunks, meters microphone frequency magnitudes using Web Audio, and auto-stops by configured duration. The hook default is 120 seconds; inspect caller configuration separately from the unused server 180-second constant. `isPaused` is a fixed state with no pause/resume operation. Retake clears blobs and restarts inactive streams. Object URL/effect cleanup and timer lifecycle require browser regression testing.

`useFaceTracking` loads BlazeFace through TensorFlow.js WebGL and estimates the first face, returning a mirrored, padded percentage bounding box via animation-frame scheduling. This supports the recording overlay; it does not produce backend gaze/posture scores. Model disposal is not explicit in hook cleanup.

`videoApi.ts` supplies health, submit, poll, history and delete wrappers, attaching localStorage bearer data. `VideoAnalysisModule::handleSubmitRecording` polls every 1500 ms until COMPLETED/FAILED. Repeated polling exceptions are logged and can leave processing active; no overall timeout or durable resume protocol is present. Async interval calls may overlap on slow networks.

## Reference playback and UI limitations

`App.tsx` uses backend `/tts/generate` and browser speech synthesis fallback, with abort/request identifiers and normalized text. Backend synthesis buffers a complete MP3. Charts use Recharts and celebratory thresholds trigger canvas-confetti. Styles live in `App.css`, `index.css` and `modules/video/video.css`. The HTML entry and SVG favicon are presentation assets.

The UI displays several construct names stronger than evidence supports (clinical guidance, mastery, emotion). Accessibility conformance, consent logging, comprehensive mobile/browser compatibility, error recovery, usability study and frontend test coverage are NOT VERIFIED. No screenshots or manual success run were produced by this audit.

## Distinct video text-alignment algorithm

`PronunciationHighlight` constructs an (n+1) by (m+1) Float32Array dynamic-programming matrix, uses exact token matches or prefix similarity, backtracks matched indices, and highlights unmatched target words. Matrix time/storage are O(nm). This differs from the backend SequenceMatcher/greedy alignment and can produce different highlights for the same texts. It uses browser speech synthesis for individual words. `VideoAnalysisModule` supplies `maxDurationSec:120`; this is the current caller setting, not merely a hook default.
