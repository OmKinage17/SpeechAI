"""Isolated deterministic audit fixtures; no application imports or model execution."""
import ast
import hashlib
import json
from pathlib import Path
from typing import Any, Dict, Optional

ROOT = Path(__file__).resolve().parents[2]
OUT = Path(__file__).resolve().parent
config_path = ROOT / "backend/video_module/config.py"
score_path = ROOT / "backend/video_module/scoring.py"
env = {"Any": Any, "Dict": Dict, "Optional": Optional}
config = ast.parse(config_path.read_text(encoding="utf-8"))
for node in config.body:
    if isinstance(node, (ast.Assign, ast.AnnAssign)):
        targets = node.targets if isinstance(node, ast.Assign) else [node.target]
        try:
            value = ast.literal_eval(node.value)
        except (ValueError, TypeError):
            continue
        for target in targets:
            if isinstance(target, ast.Name):
                env[target.id] = value
source = ast.parse(score_path.read_text(encoding="utf-8"))
functions = [n for n in source.body if isinstance(n, ast.FunctionDef)]
exec(compile(ast.Module(body=functions, type_ignores=[]), str(score_path), "exec"), env)
speech = env["compute_speech_scores"]({"word_count": 100, "filler_count": 4, "repetition_count": 2, "pause_ratio": 0.25, "wpm": 135, "clarity_raw": -0.5})
assert speech == {"F": 25.0, "P": 66.7, "s_filler": 0.0, "s_pause": 0.0, "s_repeat": 0.0, "s_rate": 100.0}
visual = env["compute_visual_scores"]({"face_presence_ratio": 0.8, "camera_facing_ratio": 0.7, "head_motion": 0, "posture_ok_ratio": 1})
assert visual["N"] == 100.0 and visual["E"] == 100.0
absent = env["compute_visual_scores"]({"face_presence_ratio": 0.49})
assert absent == {"N": None, "E": None}
with_default_emotion = env["compute_overall_scores"](50, 50, None, 100)
without_emotion = env["compute_overall_scores"](50, 50, None, None)
assert with_default_emotion["overall_100"] == 59.1 and without_emotion["overall_100"] == 50.0
all_missing = env["compute_overall_scores"](None, None, None, None)
assert all_missing["overall_100"] == 0.0
report = {"scope": "Synthetic arithmetic fixtures of actual AST-extracted pure scoring functions; NOT an empirical benchmark or end-to-end test", "source_sha256": {str(p.relative_to(ROOT)): hashlib.sha256(p.read_bytes()).hexdigest() for p in [config_path, score_path]}, "speech_fixture": speech, "visual_without_emotion_input": visual, "face_absent": absent, "fusion_with_default_emotion": with_default_emotion, "fusion_without_emotion": without_emotion, "all_missing": all_missing, "checks_passed": 5}
(OUT / "scoring_validation_results.json").write_text(json.dumps(report, indent=2), encoding="utf-8")
print("Five isolated scoring checks passed; results saved within survey analysis directory.")
