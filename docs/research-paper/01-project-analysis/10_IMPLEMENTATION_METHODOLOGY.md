> Repository audit: 12 November 2026. Evidence is the current working tree, including pre-existing uncommitted changes. **Implemented** means a source path exists; it does not establish successful execution or clinical validity. **Partial** means a material behavior is missing or provisional. **Planned** means documentation/proposal only. **NOT VERIFIED** means evidence is insufficient. No secrets or personal records were inspected or reproduced. All paths below are repository-relative.

# Implementation methodology

## Method reconstructed from implementation

This describes observable structure, not verified historical development order, team roles or completed sprints.

1. React requests microphone/camera access, prepares prompts/drills, and records browser media.
2. FastAPI receives multipart media; FFmpeg standardizes audio or extracts audio/frames.
3. Shared Whisper produces English text, word timestamps and segment log probabilities.
4. Transcript rules, inter-word energy/gaps and landmark geometry derive proxy indicators.
5. Rules produce fallback scores; a pretrained-backbone regression model may replace audio sub-scores/composite.
6. Threshold conditions select exercises; provider calls or templates add practice text/advice.
7. MongoDB stores structured records; reporting combines history and derives UI analytics.
8. React renders results, event highlights, charts, history and practice rewards.

The offline pipeline maps source annotations to six targets, loads/resamples/crops audio, standardizes targets, trains a multi-output Wav2Vec2 head and selects a checkpoint by validation loss. `evaluate.py` computes MAE/RMSE/Pearson/R? on the supplied metadata; it does not ensure independent test membership.

## Decisions and consequences

| Choice | Plausible rationale (inference) | Limitation |
|---|---|---|
| Shared lazy Whisper | Avoid repeated loads | Cold-start latency, per-worker memory, concurrency concerns |
| Batch capture/upload | Simple browser transport | Not server streaming; waits for full recording |
| Explicit formulas | Inspectable calculations | Threshold validity and calibration unknown |
| Optional local/API/rule paths | Graceful degradation | Environment-dependent outputs and provenance |
| Row-wise split | Simple training validation | Speaker/episode leakage risk |
| 15-second crop | Bound acoustic compute | Full-recording targets can mismatch input |
| Five-second fusion | Simple synchronized display | Boundary issues and defaults, no learned fusion |
| Flexible Mongo payloads | Nested data persistence | No schema/index/version enforcement |
| Backend/training copies | Deployment convenience | Duplicate config/model/scaler drift |

## Reproduction sequence: proposed, not executed

Record Git revision and working-tree diff, dataset/model hashes, runtime/package/binary versions, OS/hardware, seeds and split IDs. Provision a separate environment, MongoDB and trusted weights. Install backend requirements plus the full local-scorer dependencies; their versions need pinning. From `backend/`, `uvicorn main:app --host 127.0.0.1 --port 8000` matches the import layout. From `frontend/`, use `npm ci`, `npm run dev`, and later `npm run build` for deployment preparation. Use HTTPS or localhost for capture permissions. Set documented environment variable names via protected configuration, not source edits.

Preserve immutable train/development/test manifests grouped by speaker/episode. Run dataset preparation into a versioned destination, not over the only existing metadata. `create_sample_dataset.py` defaults can overwrite metadata with tones/random labels; do not use it as research data. The supplied notebook has 11 cells and no saved outputs; its evaluation command reuses training metadata and requires correction before reporting test results.

Audit actions were read-only application inspection, source parsing, JSON/CSV inventory and isolated assertions. No dependency install, app/model launch, provider call, dataset regeneration or application refactor occurred. All newly created material is in this documentation directory.
