> Repository audit: 12 November 2026. Evidence is the current working tree, including pre-existing uncommitted changes. **Implemented** means a source path exists; it does not establish successful execution or clinical validity. **Partial** means a material behavior is missing or provisional. **Planned** means documentation/proposal only. **NOT VERIFIED** means evidence is insufficient. No secrets or personal records were inspected or reproduced. All paths below are repository-relative.

# System architecture

## Observed component arrangement

The implementation is one React SPA and one FastAPI application with an included video router. Video is **not** an independently deployed port-8001 service as described in the historical DOCX plan. MongoDB is external to the API process. Models and video job state are cached within the process.

```mermaid
flowchart TD
  B[Browser React SPA] -->|multipart speech| A[FastAPI main.py]
  B -->|multipart video and polling| V[Included video router]
  B --> L[Live Web Speech recognition]
  B --> BF[BlazeFace via TensorFlow.js]
  A --> FF[FFmpeg 16 kHz mono WAV]
  FF --> W[Shared lazy Whisper base]
  W --> R[Transcript and timing rules]
  FF --> M[Optional Wav2Vec2 local scorer]
  R --> S[Score selection and recommendations]
  M --> S
  V --> J[asyncio task and process-local job cache]
  J --> FF
  J --> CV[5 FPS frames and MediaPipe tasks]
  CV --> F[5-second fusion and weighted scoring]
  W --> F
  A --> DB[(MongoDB speechai_db)]
  J --> DB
  A --> P[Conditional Groq / Gemini / Edge TTS]
  J --> G[Conditional Gemini coaching]
```

`backend/main.py` injects `db` and `get_whisper_model` into `video_module.router.init_router`. The worker receives a model instance and collection handle; this is simple dependency injection, not a service boundary. The backend-local scoring adapter imports lazily so failures can fall through to external/rule feedback.

## Audio request lifecycle

Record ? upload ? temporary file ? FFmpeg conversion ? Whisper transcription ? optional target comparison ? heuristic metrics and recommendations ? local scorer attempt ? external/rule feedback fallback ? score-source selection ? streak update ? database insert ? JSON response ? temporary cleanup.

Model scoring changes the final score/sub-scores but does not replace returned transcript-derived counts. `evaluate_results_with_gemini` retains a historical name despite selecting several sources. Provider feedback source is returned internally but is not included as a distinct response field; `score_source` identifies scoring rather than all feedback provenance.

## Video lifecycle

```mermaid
sequenceDiagram
 participant UI as React video workflow
 participant API as video router
 participant C as job_cache
 participant J as process_video_job
 participant DB as MongoDB
 UI->>API: POST /video/analyze
 API->>C: QUEUED job
 API->>DB: queued record, if available
 API->>API: obtain lazy Whisper model
 API->>J: asyncio.create_task
 API-->>UI: 202 and job_id
 J->>C: PROCESSING and stage updates
 J->>J: media, ASR, frames, fusion, scoring
 loop every 1500 ms
 UI->>API: GET /video/session/job_id
 API->>C: lookup first
 API-->>UI: status or result
 end
 J->>DB: completed payload or failure
 J->>C: result
 J->>J: cleanup in finally
```

The response is not guaranteed immediate: obtaining Whisper before task creation can cold-load weights. `asyncio.create_task` does not move synchronous FFmpeg, ASR, vision or PyMongo operations into a separate process/thread; those operations can block the event loop. No durable task queue, cancellation, backpressure, job TTL or worker recovery is implemented. Cache-first polling can return stale data after deletion. Multiple server workers would not share cache/model instances.

## Deployment topology

Development code defaults the frontend API to `http://127.0.0.1:8000`; production defaults to same-origin relative paths unless `VITE_API_BASE_URL` is supplied. `VITE_VIDEO_API_URL` can override the video **base including its route prefix**. Reverse proxy, HTTPS termination, production hosting, process replication and MongoDB availability are NOT VERIFIED. Suggested deployment controls are documented in 11; they are proposals.
