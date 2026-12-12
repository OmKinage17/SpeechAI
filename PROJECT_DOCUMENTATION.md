# SpeechAI Project Documentation

## 1. Project Overview

SpeechAI is an AI-assisted speech therapy and communication analysis platform. It supports:

- **Speech Fluency Analysis (Module 1):** Records or uploads audio, transcribes it, detects fillers, repetitions, pauses, speech rate, WER, and pronunciation mismatches, then generates feedback and exercise recommendations.
- **Video and Communication Analysis (Module 2):** Uploads or records a video, analyzes speech and visual communication, and combines fluency, clarity, gaze, posture, head stability, and emotion-related measures into a multimodal report.
- **Practice and Exercise Management:** Generates practice passages and recommends exercises based on detected performance.
- **Progress Tracking:** Stores analysis sessions, computes streaks, and presents dashboards and historical reports.
- **In-house Speech Scoring:** Uses a Wav2Vec2-based six-output regression model instead of relying only on external AI services.
- **Model Evaluation:** Provides reproducible benchmark, statistical, and reporting tools for the trained model.

---

## 2. Technology Stack

### Frontend

| Technology | Purpose |
|---|---|
| React 19 | User interface and state management |
| TypeScript | Typed frontend implementation |
| Vite 8 | Development server and production bundling |
| React DOM | Browser rendering |
| Recharts | Analytics charts and visualizations |
| Lucide React | Interface icons |
| Canvas Confetti | Progress and success effects |
| MediaRecorder and `getUserMedia` APIs | Browser audio/video recording |
| Web Speech / Speech Synthesis APIs | Live recognition and text-to-speech fallbacks |
| TensorFlow.js / BlazeFace dependencies | Browser-side ML-related dependencies included in the project |

### Backend

| Technology | Purpose |
|---|---|
| Python | Primary backend and ML implementation language |
| FastAPI | REST API, validation, file uploads, CORS, and streaming responses |
| Uvicorn | ASGI server |
| Pydantic | Request and response data structures |
| MongoDB / PyMongo | Users, exercise configuration, and analysis-session storage |
| OpenAI Whisper (`base`) | Speech transcription and word timestamps |
| jiwer | Word Error Rate and pronunciation comparison |
| FFmpeg / static-ffmpeg | Audio conversion, video probing, frame extraction, and video audio extraction |
| librosa / NumPy / soundfile | Audio loading and signal processing |
| PyTorch | Loading and running the in-house speech scorer |
| Hugging Face Transformers | Wav2Vec2 backbone |
| MediaPipe Tasks | Face landmarks, gaze proxy, pose, and posture analysis |
| OpenCV | Frame decoding and video/image processing |
| Groq | Text and feedback-generation provider |
| Google Gemini | Evaluation and multimodal feedback provider |
| Edge TTS | Server-generated speech audio |
| HTTPX | HTTP calls to external AI providers |

---

## 3. Project Directory Structure

```text
Speech_ML/
├── backend/
│   ├── main.py                   # FastAPI application and Module 1 APIs
│   ├── audio_utils.py            # FFmpeg audio conversion helper
│   ├── requirements.txt          # Backend runtime dependencies
│   ├── run_all_tests.py          # Sequential backend test runner
│   ├── ml_model/                 # Backend copy/integration of the 6-output scorer
│   │   ├── model.py              # Wav2Vec2 + attentive pooling architecture
│   │   ├── config.py             # Model and training configuration
│   │   ├── dataset.py            # Dataset/scaler utilities
│   │   ├── inference.py          # Audio preprocessing and model prediction
│   │   ├── audio_windows.py      # Chunk/window scoring for longer recordings
│   │   └── service.py            # Lazy model loading and backend adapter
│   ├── video_module/             # Module 2 multimodal pipeline
│   │   ├── router.py             # Video upload, status, history, and delete APIs
│   │   ├── jobs.py               # Asynchronous video-processing worker
│   │   ├── media_utils.py        # Video probe and audio extraction
│   │   ├── frame_sampler.py      # 5 FPS frame extraction
│   │   ├── speech_features.py    # Whisper-based speech measurements
│   │   ├── vision_features.py    # MediaPipe face and pose measurements
│   │   ├── windows.py            # 5-second speech/video timeline fusion
│   │   ├── scoring.py            # Speech, visual, and overall scores
│   │   ├── feedback.py           # Multimodal recommendation generation
│   │   ├── schemas.py            # Video API response structures
│   │   ├── config.py             # Thresholds, limits, and weights
│   │   └── models/               # MediaPipe FaceLandmarker and PoseLandmarker models
│   └── tests/                    # Auth, API, scoring, ML, and video test suites
│
├── frontend/
│   ├── src/
│   │   ├── App.tsx               # Main dashboard, fluency, exercises, auth, and history UI
│   │   ├── App.css               # Main application styling
│   │   ├── api.ts                # Shared backend URL configuration
│   │   └── modules/video/
│   │       ├── VideoAnalysisModule.tsx
│   │       ├── videoApi.ts
│   │       ├── types.ts
│   │       ├── hooks/
│   │       └── components/       # Recording, processing, metrics, and report UI
│   ├── public/
│   ├── package.json
│   ├── vite.config.ts
│   └── dist/                     # Built frontend artifacts
│
├── speech_scoring_model/         # Standalone model training and export package
│   ├── prepare_unified_dataset.py
│   ├── create_sample_dataset.py
│   ├── dataset.py
│   ├── model.py
│   ├── train.py
│   ├── evaluate.py
│   ├── inference.py
│   ├── export_model.py
│   ├── service.py
│   └── train_on_colab_or_kaggle.ipynb
│
├── checkpoints/
│   ├── best_model.pt             # Trained Wav2Vec2 speech scorer
│   ├── scaler.json               # Output target scaler
│   ├── training_history.json
│   └── loss_curve.png
│
├── dataset/
│   ├── metadata.csv
│   ├── archive (8)/              # UCLASS-format audio
│   ├── archive (9)/              # LibriStutter data
│   ├── archive (10)/             # SEP-28k and FluencyBank data
│   ├── Libri_Stutter/
│   ├── Stuttering Events in Podcasts Dataset (SEP-28k)/
│   └── UCLASS Stuttered Speech Clips (SEP-28k Format)/
│
├── model_evaluation/             # Independent, reproducible model validation
│   ├── run_evaluation.py
│   ├── evaluate_model.py
│   ├── audit_data.py
│   ├── classification_metrics.py
│   ├── regression_metrics.py
│   ├── report_generation.py
│   ├── generate_graphs.py
│   └── statistical_analysis/
│
├── temp_audio/                   # Temporary Module 1 audio files
├── backend/video_module/temp_media/ # Temporary Module 2 uploads/media
├── .env                          # Local environment variables
└── package/documentation files
```

---

## 4. System Architecture

```mermaid
flowchart TD
    User[User in Browser] --> UI[React + TypeScript + Vite]
    UI -->|HTTP REST / multipart audio-video| API[FastAPI Application]
    UI -->|Bearer token| API

    API --> Auth[Authentication and streak logic]
    API --> M1[Module 1 Speech Analysis]
    API --> M2[Module 2 Video Analysis]
    API --> Practice[Practice text and exercise APIs]
    API --> TTS[Edge TTS endpoint]

    M1 --> Convert1[FFmpeg: 16 kHz mono WAV]
    Convert1 --> Whisper1[Whisper base transcription]
    Whisper1 --> Rules[Fillers, stammers, pauses, WPM, WER]
    Rules --> Wav2Vec2[Wav2Vec2 six-parameter scorer]
    Wav2Vec2 --> M1Score[Final score and sub-scores]
    Rules --> M1Score
    M1Score --> Feedback1[Rules, database feedback, Gemini/Groq]

    M2 --> Upload[Upload and create asynchronous job]
    Upload --> Probe[FFprobe video metadata]
    Upload --> AudioExtract[FFmpeg audio extraction]
    AudioExtract --> Whisper2[Whisper transcription]
    Whisper2 --> SpeechFeatures[Speech and pronunciation features]
    Upload --> Frames[FFmpeg sample at 5 FPS]
    Frames --> MediaPipe[FaceLandmarker and PoseLandmarker]
    SpeechFeatures --> Fusion[5-second timeline fusion]
    MediaPipe --> Fusion
    Fusion --> Multimodal[Fluency, clarity, gaze, posture, emotion scores]
    SpeechFeatures --> Wav2Vec2
    Multimodal --> Feedback2[Rule-based and Gemini feedback]

    Auth --> Mongo[(MongoDB)]
    Practice --> Mongo
    Feedback1 --> Mongo
    Feedback2 --> Mongo
    API --> Groq[Groq API]
    API --> Gemini[Gemini API]
    API --> Edge[Edge TTS]

    Mongo --> UI
    API --> UI
```

---

## 5. Module 1: Audio Speech Fluency Flow

1. The React application records audio with `MediaRecorder` or accepts browser/user audio input.
2. The frontend sends `multipart/form-data` to `POST /analyze/speech`.
3. FastAPI stores the upload temporarily and converts it to 16 kHz mono WAV using FFmpeg.
4. Whisper transcribes the recording with word timestamps.
5. The backend calculates:
   - Duration
   - Word count
   - Words per minute
   - Filler-word count
   - Stammer/repetition events
   - Long pauses
   - Acoustic clarity proxy
   - WER when a target sentence is supplied
   - Word alignment mismatches
6. A rule-based score combines filler, stammer, pause, speech-rate, and clarity sub-scores.
7. The in-house Wav2Vec2 scorer predicts:
   - `wpm`
   - `filler_count`
   - `stammer_count`
   - `pause_count`
   - `clarity`
   - `wer`
8. If the trained checkpoint and scaler are available, their composite score and sub-scores are preferred over the rule-only result.
9. Exercise feedback is obtained from database trigger conditions, then enriched by Gemini/Groq or rule-based fallback text.
10. The session is saved in MongoDB and returned to the frontend for charts and reports.

### Important Audio API Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| `POST` | `/auth/register` | Create a user |
| `POST` | `/auth/login` | Authenticate and issue a bearer token |
| `GET` | `/practice/generate` | Generate practice text |
| `GET` | `/exercises` | Fetch available exercises |
| `POST` | `/analyze/speech` | Analyze uploaded or recorded speech |
| `GET` | `/reports/{user_id}` | Fetch Module 1 session history |
| `GET` | `/reports/{user_id}/analytics` | Fetch combined analytics data |
| `GET` | `/tts/generate` | Generate text-to-speech audio |
| `GET` | `/` | Service health and database status |

---

## 6. Module 2: Video and Communication Flow

1. The video frontend obtains camera and microphone access and starts a maximum 120-second recording.
2. `POST /video/analyze` receives the video, task type, optional prompt, and authorization header.
3. The backend saves the file under `backend/video_module/temp_media/`, creates a UUID job, and starts an asynchronous worker.
4. The initial status is `QUEUED`; the frontend polls `/video/session/{job_id}` every 1.5 seconds.
5. The worker:
   - probes duration and streams;
   - extracts mono WAV audio with FFmpeg;
   - transcribes it with Whisper and extracts speech features;
   - optionally runs the in-house scorer on audio windows;
   - extracts 5 FPS frames with FFmpeg;
   - analyzes each frame with MediaPipe;
   - generates synchronized 5-second fusion windows;
   - calculates speech, clarity, non-verbal, and emotion scores;
   - requests concise Gemini coaching when configured;
   - stores the completed payload in MongoDB and cleans temporary files.

### Video API Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| `GET` | `/video/health` | Module 2 health |
| `POST` | `/video/analyze` | Submit video and receive a job ID |
| `GET` | `/video/session/{job_id}` | Poll processing status or retrieve report |
| `GET` | `/video/reports/{user_id}` | Retrieve completed video reports |
| `DELETE` | `/video/session/{job_id}` | Delete an owned session |

### Multimodal Scoring

The worker combines:

- **F - Fluency:** filler rate, pauses, repetitions, and speech pace
- **P - Clarity:** normalized Whisper confidence
- **N - Non-verbal:** camera-facing/gaze, head stability, and posture
- **E - Emotion:** emotion balance from visual aggregation
- Optional grammar and vocabulary scores can be included but currently default to unavailable

Available dimensions are dynamically renormalized when one or more modalities are missing, for example when a video has no usable audio or a face is not visible.

---

## 7. In-house Machine Learning Model

### Architecture

```mermaid
flowchart LR
    Audio[16 kHz mono raw waveform] --> Wav2Vec2[facebook/wav2vec2-base]
    Wav2Vec2 --> Hidden[Sequence hidden states]
    Hidden --> Pool[Masked attentive pooling]
    Pool --> Dense1[Linear: hidden to 256]
    Dense1 --> LN1[LayerNorm]
    LN1 --> GELU1[GELU]
    GELU1 --> Dropout1[Dropout]
    Dropout1 --> Dense2[Linear: 256 to 128]
    Dense2 --> LN2[LayerNorm]
    LN2 --> GELU2[GELU]
    GELU2 --> Dropout2[Dropout]
    Dropout2 --> Output[Linear: 128 to 6 outputs]
    Output --> Metrics[WPM, fillers, stammers, pauses, clarity, WER]
```

### Model Outputs

| Output | Meaning |
|---|---|
| `wpm` | Speaking rate in words per minute |
| `filler_count` | Number of detected filler events |
| `stammer_count` | Repetitions, prolongations, or stammer indicators |
| `pause_count` | Number of long pause indicators |
| `clarity` | Acoustic clarity score on a 0-10 scale |
| `wer` | Disfluency/deviation proxy on a 0-1 scale |

The default training setup uses Huber loss, weighted multi-task output loss, 15-second audio windows, batch size 8, a 256-dimensional regression hidden size, and 30 epochs.

### Training Inputs

The unified corpus metadata combines:

- UCLASS
- LibriStutter
- SEP-28k
- FluencyBank

Training metadata preparation is handled by `speech_scoring_model/prepare_unified_dataset.py`. Training can run locally or in the included Colab/Kaggle notebook.

### Evaluation

`model_evaluation/` loads the existing model class, checkpoint, scaler, metadata, and validation split. It supports:

- CUDA-required reproducible evaluation
- FP32 and FP16 benchmarking
- Worker/process benchmarking
- Batched checkpointed predictions
- Atomic batch outputs and resumable execution
- Regression, classification, audit, and statistical reports
- Report and figure generation

The evaluation README documents the command:

```powershell
python -m model_evaluation.run_evaluation --device cuda --resume
```

---

## 8. Frontend Structure and User Flow

The main React component owns the primary application state. It provides:

- Dashboard and progress metrics
- Authentication modal
- Fluency practice and recording
- Exercise browsing and text generation
- Video/communication module
- Historical session reports
- Analytics and Recharts visualizations

The video module has its own:

- setup and device check
- recording panel
- configuration panel
- processing state
- score overview
- timeline view
- feedback list
- pronunciation and speech metrics
- historical reports

Frontend API configuration is in `frontend/src/api.ts`:

- Development default: `http://127.0.0.1:8000`
- Production or custom backend: `VITE_API_BASE_URL`
- Optional video override: `VITE_VIDEO_API_URL`

---

## 9. Database Design

MongoDB database: `speechai_db`

Main collections used by the application:

| Collection | Main purpose |
|---|---|
| `users` | Accounts, password hashes, streak counts, and practice dates |
| `exercises` | Exercise definitions and trigger conditions |
| `analysis_sessions` | Module 1 audio analyses and reports |
| `video_sessions` | Module 2 asynchronous jobs and completed reports |

MongoDB is optional at startup: if connection fails, the API remains available where possible, but database-dependent operations return errors or empty data as implemented.

---

## 10. Configuration and Environment Variables

Create or update the root `.env` file. Do not commit API keys or credentials.

| Variable | Used for |
|---|---|
| `MONGODB_URI` | MongoDB connection; defaults to `mongodb://localhost:27017` |
| `GROQ_API_KEY` | Groq text generation and fallback feedback |
| `GEMINI_API_KEY` | Gemini speech and multimodal evaluation |
| `ENABLE_EMOTION` | Enables/disables emotion-related video processing configuration |
| `VITE_API_BASE_URL` | Frontend backend URL in deployed environments |
| `VITE_VIDEO_API_URL` | Optional separate frontend URL for video endpoints |

The backend loads environment variables from the process environment, root `.env`, and backend-relative `.env` locations.

---

## 11. Setup and Running the Project

### Prerequisites

- Python 3.10+ (the current environment uses Python 3.12)
- Node.js and npm
- MongoDB running locally or a reachable MongoDB URI
- FFmpeg/ffprobe available in `PATH`, or static-ffmpeg support
- Optional NVIDIA GPU and CUDA for model evaluation/training

### Backend

From the project root:

```powershell
cd backend
python -m pip install -r requirements.txt
python -m pip install torch transformers torchaudio
python -m uvicorn main:app --reload --host 127.0.0.1 --port 8000
```

The backend also depends on additional packages declared or needed by the ML/video modules, including PyTorch, Transformers, and MediaPipe. Install the speech scoring requirements when training or when the local model dependencies are absent:

```powershell
python -m pip install -r speech_scoring_model\requirements.txt
```

API documentation is typically available at:

- `http://127.0.0.1:8000/docs`
- `http://127.0.0.1:8000/redoc`

### Frontend

```powershell
cd frontend
npm install
npm run dev
```

Production build:

```powershell
npm run build
```

Lint:

```powershell
npm run lint
```

### Model Training

Prepare the unified dataset:

```powershell
python speech_scoring_model\prepare_unified_dataset.py --dataset_dir dataset --output_file dataset\metadata.csv
```

Train:

```powershell
python speech_scoring_model\train.py --data_dir dataset --metadata_file dataset\metadata.csv --output_dir checkpoints --epochs 25 --batch_size 16 --device cuda --fp16
```

Place `best_model.pt` and `scaler.json` in `checkpoints/` for backend auto-discovery.

---

## 12. Testing

Run the project test runner from the repository root:

```powershell
cd backend
python run_all_tests.py
```

Test coverage includes:

- Authentication and user flow
- Backend API behavior
- Streak logic
- Analytics calculations
- Groq response generation
- Pronunciation alignment
- Speech pathology and feedback logic
- In-house ML model integration
- Video and multimodal ML speech behavior

The runner executes the suite as separate Python processes and reports success or failure for each test file.

---

## 13. Data and Temporary Files

- Raw recordings are temporary and removed after analysis.
- Video uploads and extracted frames are cleaned after successful or failed video jobs.
- MongoDB stores report metadata and user-facing results, not raw media files by default.
- The `checkpoints/` directory contains trained model artifacts.
- The `dataset/` directory contains source datasets and metadata.
- `model_evaluation/results/` contains resumable progress and prediction artifacts.

---

## 14. Fallback and Resilience Behavior

- If MongoDB is unavailable, authentication and database-backed features are not usable.
- If the in-house checkpoint/scaler is unavailable, the backend falls back to rule-based scoring and external feedback where configured.
- If Whisper loading or transcription fails, an appropriate error or degraded response is returned.
- If MediaPipe models or a face/pose is unavailable, visual dimensions are marked unavailable or receive safe defaults.
- If no audio track is present in a video, visual analysis can still proceed, but speech metrics remain unavailable.
- Gemini is used only when `GEMINI_API_KEY` exists; Groq and rule-based feedback provide alternative or fallback behavior.
- Video jobs are tracked in memory and can also be read from MongoDB after persistence.
