> Repository audit: 12 November 2026. Evidence is the current working tree, including pre-existing uncommitted changes. **Implemented** means a source path exists; it does not establish successful execution or clinical validity. **Partial** means a material behavior is missing or provisional. **Planned** means documentation/proposal only. **NOT VERIFIED** means evidence is insufficient. No secrets or personal records were inspected or reproduced. All paths below are repository-relative.

# Database and data flow

## Observed persistence model

MongoDB database name is `speechai_db`; `MONGODB_URI` configures its connection with a local default. Schemas are inferred from dictionary writes, not formal MongoDB validators. MongoDB server/version/production backup status and current collection contents are NOT VERIFIED; the audit did not connect to the database.

| Collection | Fields supported by writer/reader | Relationships / lifecycle |
|---|---|---|
| `users` | UUID string `_id` (or anonymous sentinel), name, email, password_hash for registered users, created_at, streak_count, last_practice_date | Session user_id references are application-level; no FK enforcement |
| `exercises` | String `_id`, title, trigger_condition, feedback_message, description, difficulty | Recommendations store identifiers; `seed_exercises` may drop/reseed the collection when feedback schema is absent |
| `analysis_sessions` | Full audio response plus user_id, session_category, created_at; Mongo-generated `_id` | Current speech endpoint writes here, including exercise sessions |
| `practice_sessions` | Reader expects historical practice fields such as target/spoken text, WER/pronunciation_score, created_at | Read by reports; no current insert writer located |
| `video_sessions` | Job string `_id`, job_id/user_id/status/stage/timestamps/task_type/prompt_text; result speech/visual/timeline/scores/feedback/warnings/timings/rtf | Queue insert then result upsert or failed update; DB deletion route exists |

No separate materialized reports collection or database index creation was found. A duplicate-email pre-check is not a unique database constraint. UUID session_id and Mongo `_id` are distinct in audio sessions, while video generally uses job_id as `_id`. Dates are Python UTC datetimes in audio/user writes and ISO strings in video writes; report serialization normalizes several cases.

```mermaid
erDiagram
 USERS ||--o{ ANALYSIS_SESSIONS : user_id
 USERS ||--o{ VIDEO_SESSIONS : user_id
 USERS ||--o{ PRACTICE_SESSIONS : legacy_user_id
 EXERCISES }o--o{ ANALYSIS_SESSIONS : recommended_identifiers
```

The diagram expresses logical associations, not database constraints or an explicit join table.

## Data lifecycle and trust boundaries

1. Browser holds raw media chunks, preview object URLs, auth data and live recognition text.
2. API writes raw uploads to local temporary storage and derives a 16 kHz mono WAV.
3. ASR yields transcript, segments and word timing; rules generate events and score inputs.
4. Optional local inference uses only the initial configured audio window, while ASR can cover the whole session.
5. External feedback may receive transcripts/metrics; practice generation and TTS transmit text.
6. MongoDB stores transcripts, target text, session metrics, feedback and video feature/timing reports.
7. Audio/video processing attempts deletion of raw temporary files and extracted frames in `finally`. Abrupt process termination or early pre-worker failure can leave orphans; no sweeper was found.

Raw-media cleanup does not anonymize persisted transcripts, user details, prompts or cloud requests. No retention TTL, account deletion workflow, export/audit log, at-rest encryption configuration or consent ledger was found. Temporary directories were inventoried by location, without inspecting their media contents.

## Aggregation caveats

`get_user_reports` reads all matching practice, audio-analysis and completed video records, normalizes video scores/speech fields and sorts them before `compute_user_analytics`. Full history is held in memory without pagination. Differences between score types make mixed-session trajectories difficult to interpret.

Analytics uses first/last up to three sessions, OLS over session ordinal, EMA alpha=0.35, filler-per-minute normalization with a minimum duration denominator, rule tiers and weak-word frequency dictionaries/sets. Missing WER can be substituted with final_score-derived ?accuracy?; radar/default sub-scores can create apparently observed values. ?Mastered? weak words means absent from the latest mismatch list, not demonstrated re-testing. These outputs are product heuristics, not longitudinal research outcomes.

Daily streak comparisons use UTC date strings (`update_user_streak`), rather than the learner's local calendar. Concurrent read/modify/write updates are not transactional.
