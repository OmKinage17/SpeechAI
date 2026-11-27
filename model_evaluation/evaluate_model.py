"""Compatibility entrypoint and verified path/split helpers for CUDA evaluation."""
from __future__ import annotations
import json
from pathlib import Path
import sys
import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

PARAMETERS = ['wpm', 'filler_count', 'stammer_count', 'pause_count', 'clarity', 'wer']

def resolve_audio(root: Path, relative: str) -> Path | None:
    direct = root / relative
    if direct.is_file():
        return direct
    aliases = {'archive (8)': 'UCLASS Stuttered Speech Clips (SEP-28k Format)',
               'archive (9)': 'Libri_Stutter',
               'archive (10)': 'Stuttering Events in Podcasts Dataset (SEP-28k)'}
    parts = Path(relative).parts
    if parts and parts[0] in aliases:
        candidate = root / aliases[parts[0]] / Path(*parts[1:])
        if candidate.is_file():
            return candidate
    return None

def verify_split(df: pd.DataFrame, scaler_path: Path, fraction: float, seed: int):
    train_idx, val_idx = train_test_split(np.arange(len(df)), test_size=fraction,
                                          random_state=seed, shuffle=True)
    scaler = json.loads(scaler_path.read_text(encoding='utf-8'))
    train = df.iloc[train_idx]
    assert not set(train_idx) & set(val_idx)
    for col in PARAMETERS:
        values = train[col].to_numpy(dtype=float)
        stats = {'means':float(np.mean(values)), 'stds':float(np.std(values)),
                 'mins':float(np.min(values)), 'maxs':float(np.max(values))}
        if stats['stds'] <= 1e-6:
            stats['stds'] = 1.
        for name, value in stats.items():
            if not np.isclose(value, scaler[name][col], rtol=0, atol=1e-8):
                raise RuntimeError(f'Original split reconstruction failed scaler {name}/{col}; refusing evaluation')
    # Matching moments corroborate, but do not prove historical row ordering.
    return train_idx, val_idx

if __name__ == '__main__':
    from model_evaluation.run_evaluation import main
    main()
