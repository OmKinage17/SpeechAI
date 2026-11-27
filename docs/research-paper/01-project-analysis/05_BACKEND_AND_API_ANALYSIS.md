> Repository audit: 12 November 2026. Evidence is the current working tree, including pre-existing uncommitted changes. **Implemented** means a source path exists; it does not establish successful execution or clinical validity. **Partial** means a material behavior is missing or provisional. **Planned** means documentation/proposal only. **NOT VERIFIED** means evidence is insufficient. No secrets or personal records were inspected or reproduced. All paths below are repository-relative.

# Backend and API analysis

## Application structure

`backend/main.py` constructs FastAPI, wildcard CORS, MongoDB connection and the included video router. Startup seeds exercises and an anonymous user; the connection attempt also occurs during import. If MongoDB selection fails, `db=None` remains and some routes degrade while others fail. There is no explicit connection retry or separate service/repository layer.

## Executable route contract

| Method and route | Handler and source | Inputs / outputs | Access behavior |
|---|---|---|---|
| GET `/` | `main.py::read_root` | healthy label, timestamp, database flag | Public; not deep model health |
| POST `/auth/register` | `register_user` | JSON name/email/password; success message | DB needed; duplicate pre-check |
| POST `/auth/login` | `login_user` | JSON email/password; token and selected user fields | Custom bearer token |
| GET `/practice/generate` | `generate_practice_text` | topic, length, exercise_id, level; text/source/level | Public; conditional provider calls |
| GET `/exercises` | `get_exercises` | Exercise documents | Public; database-dependent fallback |
| GET `/reports/{user_id}` | `get_user_reports` | streak, combined sessions, analytics | Valid token overrides path identity; otherwise caller path accepted |
| GET `/reports/{user_id}/analytics` | `get_user_analytics_endpoint` | Derived analytics | Same behavior as reports |
| POST `/analyze/speech` | `analyze_speech` | Multipart audio, optional target_sentence/exercise_id/exercise_title | Valid main token or anonymous |
| GET `/tts/generate` | `generate_tts` | text, optional voice; MP3 response | Public external synthesis |
| GET `/video/health` | `video_module/router.py::video_health` | status and DB availability | Public, does not verify model readiness |
| POST `/video/analyze` | `submit_video_analysis` | Multipart video/task_type/prompt_text; 202 job object | Parses token identity without signature validation |
| GET `/video/session/{job_id}` | `get_session_status` | Cached/persisted job status or report | No ownership/auth check |
| GET `/video/reports/{user_id}` | `get_user_video_reports` | Completed report list | Parsed bearer identity overrides path; absent token accepts path |
| DELETE `/video/session/{job_id}` | `delete_video_session` | Delete DB record matching job and parsed identity | Identity verification deficient; cache not removed |

FastAPI's standard generated API docs are framework behavior; runtime OpenAPI output was not fetched. Historical `/practice/submit` and `/reports/{user_id}/session/{id}` routes do not occur in the current route decorators. A `user_id` multipart field in an old test is not an identity input to `analyze_speech`.

## Speech response and processing

The response contains session_id, transcript, duration_sec, word_count, wpm, filler counts/types/timed details, repetition events/details, pause counts/details, sub_scores, final_score, score_source, rule feedback, recommended exercise identifiers, AI feedback, optional target/WER/mismatch information, exercise metadata and streak_count. A database insert adds user_id/session_category/created_at. Most responses are ordinary dictionaries; only the video submission declares a Pydantic response model. Detail schema classes exist but are not applied to the polling route.

`analyze_speech` performs synchronous file copying, subprocess conversion, ASR and optional CPU inference inside an async endpoint. It computes rule recommendations **before** local model score override. A finite model score takes precedence and is clamped to 0?10. Raw heuristic metrics remain in the result. Session insert errors are logged and do not necessarily fail analysis; successful HTTP response therefore does not guarantee persistence.

## Provider flow and failure handling

`generate_custom_text_with_groq` tries configured Groq candidates, then Gemini; `generate_practice_text` uses templates when generation fails. `evaluate_results_with_gemini` tries the local scorer when audio/checkpoint are available, then Gemini, Groq, and deterministic suggestions. `query_llm` is a general helper, not a separate endpoint. Provider timeouts are per attempt, so sequential fallbacks can accumulate latency. Video uses its own optional Gemini feedback path.

Speech exceptions are broadly caught and converted into HTTP 500 with exception text. Cleanup is in `finally`. TTS explicitly rethrows HTTPException and reports missing text as 400. Video upload enforces 100 MiB in one-MiB reads and deletes a partially received oversized file with 413. Worker failures update cache and attempt DB failure persistence; transcription/vision failures can instead yield degraded completed reports. Failed database history reads can return an empty list, obscuring outage versus no history.

No pagination, request throttling, centralized exception schema, durable queue, database migration framework or production observability system was located. Security implications are assessed in 11.
