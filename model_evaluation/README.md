# Reproducible SpeechAI validation evaluation

The standalone evaluator uses the existing model class, weights, target scaler,
audio loader and collation function. It does not modify the application or train.
CUDA is mandatory: unavailable CUDA raises an error, never a CPU fallback.

## Run or resume

Run in a normal VS Code PowerShell terminal, from `E:\Speech_ML`:

```powershell
& 'C:\Users\omkin\AppData\Local\Programs\Python\Python312\python.exe' -u -m model_evaluation.run_evaluation --device cuda --resume
```

To repeat the 100-sample benchmark first, add `--benchmark`. To measure without
the full run, add `--benchmark-only`. Each trial uses the first 100 entries of
the original shuffled validation order, not training samples. FP32 and autocast
FP16 test batch sizes 1, 2, 4, 8, 16; worker tests use 0, 1, 2, 4 processes.

The earlier apparent inference stall was a sandbox permission problem in Numba's
cache temporary-file creation during librosa's lazy import. Run in the normal
local terminal, or approve the agent's out-of-sandbox execution. No packages,
PyTorch, CUDA or drivers need reinstalling.

## Progress and resumption

`results/progress.json` is live status (updated every 25 batches).
`results/benchmark.json` records each benchmark as it finishes. Each completed
batch is written atomically in `results/batches/`; an interrupted batch is
recomputed. The OS-owned `results/evaluation.lock` prevents duplicate runs and
is released on process exit, including crashes. Checkpoint, scaler, metadata,
model/data source hashes, numerical precision, library versions and validation
IDs must match before saved predictions are resumed. Completed work is reused.

For an additional human-readable terminal log:

```powershell
& 'C:\Users\omkin\AppData\Local\Programs\Python\Python312\python.exe' -u -m model_evaluation.run_evaluation --device cuda --resume 2>&1 | Tee-Object -FilePath model_evaluation\evaluation.log -Append
```

Do not launch another evaluation while the current one is healthy. There is no
need to delete the lock file after a crash; the kernel lock determines ownership.

## Scientific constraints

Original ordered pairs (batch size 2) and FP32 are retained for publication.
Wav2Vec2 group normalization depends on padding context, so larger batches or
length bucketing can change model outputs despite attention masks. Mixed
precision is benchmarked against FP32, not assumed equivalent. The fastest
measured original-pair FP32 worker/pinning configuration is selected.

The seed-42 80/20 split is reconstructed from current metadata in its saved row
order and corroborated against the training-only scaler. No original split
manifest was saved; this limits independent historical verification. See the
audit and reports for duplicate audio and recording/speaker overlap.

Predictions include the existing scaler's physically clipped inverse transform
and an unclipped inverse transform for transparency. Regression is primary.
Classification measures zero/nonzero *training-target* agreement for the three
count-named outputs, not independently verified clinical event detection.
SEP-28k targets include annotator vote counts; dataset label definitions are
heterogeneous. WER is a disfluency proxy, not transcription WER.

## Rebuild figures/reports without inference

```powershell
python -m model_evaluation.generate_graphs
```

Reports and PNG/PDF figures use completed predictions only. Historical checkpoint
aggregates are reference evidence, never substituted for fresh inference. These
are validation-set results, not an independent test-set estimate.
