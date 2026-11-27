> Repository audit: 12 November 2026. Evidence is the current working tree, including pre-existing uncommitted changes. **Implemented** means a source path exists; it does not establish successful execution or clinical validity. **Partial** means a material behavior is missing or provisional. **Planned** means documentation/proposal only. **NOT VERIFIED** means evidence is insufficient. No secrets or personal records were inspected or reproduced. All paths below are repository-relative.

# Complete technology stack

## Version interpretation

The frontend manifest declares ranges; the npm lock records exact resolutions. These are repository facts, not confirmation of currently installed versions. Python backend requirements are unpinned; the training requirements set minimums. The audit interpreter reported Python 3.12.10; that is not evidence of the training runtime.

## Frontend dependencies

| Package | Declared | Locked | Group |
|---|---|---|---|
| `@tensorflow-models/blazeface` | `^0.1.0` | `0.1.0` | dependencies |
| `@tensorflow/tfjs` | `^4.22.0` | `4.22.0` | dependencies |
| `canvas-confetti` | `^1.9.4` | `1.9.4` | dependencies |
| `lucide-react` | `^1.30.0` | `1.30.0` | dependencies |
| `react` | `^19.2.8` | `19.2.8` | dependencies |
| `react-dom` | `^19.2.8` | `19.2.8` | dependencies |
| `recharts` | `^3.10.1` | `3.10.1` | dependencies |
| `@types/canvas-confetti` | `^1.9.0` | `1.9.0` | devDependencies |
| `@types/node` | `^24.13.3` | `24.13.3` | devDependencies |
| `@types/react` | `^19.2.17` | `19.2.18` | devDependencies |
| `@types/react-dom` | `^19.2.3` | `19.2.4` | devDependencies |
| `@vitejs/plugin-react` | `^6.0.4` | `6.0.5` | devDependencies |
| `oxlint` | `^1.75.0` | `1.77.0` | devDependencies |
| `typescript` | `~6.0.2` | `6.0.3` | devDependencies |
| `vite` | `^8.2.0` | `8.2.1` | devDependencies |

React handles rendering and local hook state; TypeScript checks frontend contracts; Vite serves and bundles. Recharts supplies analytical charts; Lucide and canvas-confetti provide UI assets/rewards. TensorFlow.js and BlazeFace implement browser face bounding boxes, distinct from backend MediaPipe measurements.

## Python declarations

| Manifest | Packages and declared constraints |
|---|---|
| `backend/requirements.txt` | fastapi, uvicorn, pymongo, python-multipart, numpy, jiwer, openai-whisper, static-ffmpeg, httpx, edge-tts, python-dotenv, opencv-python, mediapipe, librosa, soundfile; **all unpinned** |
| `speech_scoring_model/requirements.txt` | torch>=2.0.0; torchaudio>=2.0.0; transformers>=4.35.0; scikit-learn>=1.2.0; pandas>=2.0.0; numpy>=1.24.0; scipy>=1.10.0; matplotlib>=3.7.0; soundfile>=0.12.0; librosa>=0.10.0; tqdm>=4.65.0 |

The backend scorer imports torch and transformers but the backend manifest does not explicitly declare the complete training/inference dependency set. Whisper may bring some dependencies transitively; that does not guarantee reproducibility. Tests also import `requests`, absent as a direct backend requirement. `pydantic` is used through FastAPI's dependency chain. ONNX export code exists but an explicit ONNX toolchain is not declared. No Python lock or container image pins were located.

## Services, binaries and platform facilities

| Technology | Source | Role and verification limit |
|---|---|---|
| MongoDB / PyMongo | `backend/main.py` | `speechai_db`; server version NOT VERIFIED |
| Whisper `base` | `get_whisper_model` | Locally loaded pretrained ASR; package/model revision not pinned |
| `facebook/wav2vec2-base` | `ScorerConfig.backbone_name` | Pretrained feature backbone; revision not pinned |
| MediaPipe Face/Pose tasks | `vision_features.py` | Local `.task` assets present; release hashes/provenance not declared |
| FFmpeg/ffprobe | `audio_utils.py`, `media_utils.py`, `frame_sampler.py` | Subprocess media decoding; binary version NOT VERIFIED |
| Groq / Google Gemini | `main.py` and `jobs.py` | Conditional external generation; model strings are attempted identifiers, availability NOT VERIFIED |
| Microsoft Edge TTS | `generate_tts` | External synthesis via `edge-tts`; browser speech synthesis fallback |
| Browser media/Web Audio/Web Speech/WebGL | frontend recorder and tracking code | Device/browser support and recognition hosting NOT VERIFIED |

`frontend/vite.config.ts` installs the React plugin. TypeScript app/node configs and `.oxlintrc.json` supply build/lint configuration. Scripts are `dev`, `build` (`tsc -b && vite build`), `lint` (`oxlint`) and `preview`. No frontend automated test script exists. `.gitignore` excludes dependencies, compiled output, credentials, raw audio, datasets and checkpoints. A fresh Git checkout therefore does not include all local research artifacts.
