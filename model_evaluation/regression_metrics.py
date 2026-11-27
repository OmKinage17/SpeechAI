"""Regression metrics used by the evaluation pipeline."""
from __future__ import annotations
import numpy as np
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

def calculate_regression_metrics(y_true: np.ndarray, y_pred: np.ndarray) -> dict[str, float | None]:
    mask = np.isfinite(y_true) & np.isfinite(y_pred)
    if not np.any(mask): return {"mae": None, "mse": None, "rmse": None, "r2": None, "support": 0}
    yt, yp = y_true[mask], y_pred[mask]
    return {"mae": float(mean_absolute_error(yt, yp)), "mse": float(mean_squared_error(yt, yp)), "rmse": float(np.sqrt(mean_squared_error(yt, yp))), "r2": float(r2_score(yt, yp)) if len(yt) > 1 and np.ptp(yt) > 0 else None, "support": int(len(yt))}
