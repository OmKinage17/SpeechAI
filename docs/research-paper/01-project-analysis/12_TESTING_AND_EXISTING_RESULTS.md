> Repository audit: 12 November 2026. Evidence is the current working tree, including pre-existing uncommitted changes. **Implemented** means a source path exists; it does not establish successful execution or clinical validity. **Partial** means a material behavior is missing or provisional. **Planned** means documentation/proposal only. **NOT VERIFIED** means evidence is insufficient. No secrets or personal records were inspected or reproduced. All paths below are repository-relative.

# Testing and existing results

## Audit checks performed

All **41 Python source files** under `backend/` and `speech_scoring_model/` parsed through Python AST without importing application modules. This checks syntax, not import resolution, dependency compatibility or runtime correctness. Audit interpreter: Python 3.12.10.

Seven existing assertion functions passed in an **isolated AST harness**:

| Source in `backend/tests/` | Functions |
|---|---|
| `test_auth_flow.py` | `test_password_hashing`, `test_tokens` |
| `test_fluency_analytics.py` | `test_filler_detection`, `test_stammer_detection` |
| `test_feedback_evaluation.py` | `test_evaluation` |
| `test_pronunciation_alignment.py` | `test_pronunciation_alignment` |
| `test_backend_api.py` | `test_tts_audio_is_buffered_before_playback` |

The harness extracted required pure functions from main.py, supplied standard-library dependencies, bypassed internal `from main` imports, supplied a minimal main namespace for TTS and used an audit-only signing constant. Existing assertions were preserved. It did not import/start FastAPI, inspect the real signing value, call providers, connect DB, load checkpoints or process media. Initial harness import/namespace errors were corrected; those were not application failures. **This is not a full-suite or end-to-end pass.**

Integration/model/browser/build tests are NOT VERIFIED. They were not run because they may create files outside the authorized documentation directory, mutate live database state, call external services or require model/dependency provisioning. No build/lint success or clinical test result is claimed.

## Test inventory and coverage limits

| Test file | Coverage and limitations |
|---|---|
| `test_auth_flow.py` | Password/token assertions; endpoint portion writes a DB user |
| `test_streak_logic.py` | DB-backed daily-state changes; uses live collections |
| `test_fluency_analytics.py` | A few handcrafted lexical and repetition examples |
| `test_pronunciation_alignment.py` | Exact match, omission, substitution and insertion highlighting |
| `test_feedback_evaluation.py` | Rule parser comparisons and conjunctions |
| `test_groq_generation.py` | Generation/fallback response structure; provider-dependent |
| `test_speech_pathology_analysis.py` | Feedback path and mocked local-score propagation |
| `test_inhouse_ml_model.py` | Checkpoint/loading/schema and mocked adapter output; missing sample can silently skip inference |
| `test_backend_api.py` | Silent WAV request mostly prints outcomes; TTS concatenation assertion |

`backend/run_all_tests.py` executes eight named scripts but omits `test_backend_api.py`. Exit-code success is narrower than full discovery and may include silently skipped checks. `requests` is imported by tests without an explicit backend requirement; pytest is not explicitly declared. No dedicated video formula/fusion/access-control tests, frontend automation, load tests or controlled clinical evaluation was found.

## Recorded training evidence

`checkpoints/` contains `best_model.pt` (379,688,882 bytes), `scaler.json`, `training_history.json`, `loss_curve.png`. The binary was not deserialized; the image was inventoried, not used as quantitative evidence. JSON history has **25 epochs**. Lowest recorded validation loss is **0.25959766175660554 at epoch 10**; first training loss=0.4369028917426749, final training loss=0.038476076674084626.

| Parameter | Recorded best-epoch validation MAE | Qualification |
|---|---:|---|
| wpm | 13.431 | Partly estimated metadata target |
| filler_count | 0.302 | Mixed event/binary/vote semantics |
| stammer_count | 0.413 | Constructed heterogeneous count |
| pause_count | 0.391 | Different source pause definitions |
| clarity | 0.969 | Heuristic target, 0?10 |
| wer | 0.116 | Disfluency proxy, not reference-conditioned WER |

These are **recorded artifact values, not independently reproduced measurements or test-set results**. History does not establish matching checkpoint epoch, training hardware, package versions, dataset revision, split membership, speaker independence or lack of leakage. A lower training loss than validation loss is visible; the reason/generalization impact requires experiment, not speculation.

`evaluate.py` can calculate MAE/RMSE/Pearson/R?, but no held-out `evaluation_metrics.csv`, prediction table or confidence intervals were found. The notebook has 11 cells with zero saved outputs. No verified clinical efficacy, fairness, baseline advantage, latency or throughput results are available.

## Dataset and sample evidence

Unified metadata: 37,370 rows, 4,712 UCLASS-labeled, 4,736 LibriStutter-labeled and 27,922 SEP-28k-labeled. All referenced audio paths exist. Numbered archive extension inventories: (8) 4,730 WAV including full recordings/clips; (9) 4,736 FLAC and 4,736 annotation CSV; (10) 32,321 WAV and four CSV. File counts are not unique valid labeled sample counts. Descriptive mirror directories have matching extension totals; byte identity was not established. No audio was listened to, transcribed or scored in this audit.

Documentation examples, generated tones/random labels and fake-scorer values (such as 8.2) are illustrative/fixture evidence only. Dashboard change percentages and mastery tiers are product computations, not intervention outcomes.

## Reproducing the isolated audit checks

Run the following Python from the repository root in a disposable interpreter. It selects existing functions/tests through AST instead of importing application startup code. It does not write files. The token constant is intentionally an audit-only placeholder. This reproduces the limited seven-function assertion check, not application integration.

```python
import ast, asyncio, contextlib, difflib, hashlib, hmac, io
import logging, math, os, re, secrets, types, typing
from datetime import datetime, timezone
from pathlib import Path

names = {
    'utc_now', 'hash_password', 'verify_password', 'generate_token',
    'verify_token', 'clean_text', 'evaluate_condition', 'detect_fillers',
    'detect_stammering', 'align_words', 'normalize_tts_text',
    'collect_tts_audio', 'compute_user_analytics',
}
source = Path('backend/main.py')
tree = ast.parse(source.read_text(encoding='utf-8'))
env = {**vars(typing), **globals(),
       'SECRET_KEY': 'audit-only-nonproduction-key',
       'logger': logging.getLogger('isolated_audit')}
module = ast.Module(body=[n for n in tree.body
    if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef))
    and n.name in names], type_ignores=[])
exec(compile(module, str(source), 'exec'), env)
env['main'] = types.SimpleNamespace(**{k: env[k] for k in names})

class StripMainImports(ast.NodeTransformer):
    def visit_ImportFrom(self, node):
        return None if node.module == 'main' else node

selected = {
    'test_auth_flow.py': ['test_password_hashing', 'test_tokens'],
    'test_fluency_analytics.py': ['test_filler_detection', 'test_stammer_detection'],
    'test_feedback_evaluation.py': ['test_evaluation'],
    'test_pronunciation_alignment.py': ['test_pronunciation_alignment'],
    'test_backend_api.py': ['test_tts_audio_is_buffered_before_playback'],
}
passed = 0
for filename, wanted in selected.items():
    path = Path('backend/tests') / filename
    tree = ast.parse(path.read_text(encoding='utf-8'))
    module = ast.Module(body=[n for n in tree.body
        if isinstance(n, ast.FunctionDef) and n.name in wanted], type_ignores=[])
    module = ast.fix_missing_locations(StripMainImports().visit(module))
    exec(compile(module, filename, 'exec'), env)
    for name in wanted:
        with contextlib.redirect_stdout(io.StringIO()):
            env[name]()
        passed += 1
        print('PASS', name)
print('Isolated functions passed:', passed)
```

For syntax-only replication, parse UTF-8 source text with `ast.parse` for `backend/**/*.py` and `speech_scoring_model/**/*.py`; do not import `main` or invoke training/test runners merely to reproduce syntax checks. Record the source hashes from document 16 with any rerun.
