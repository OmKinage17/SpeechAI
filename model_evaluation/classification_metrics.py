"""Predefined count-presence classification metrics."""
from __future__ import annotations
import numpy as np
from sklearn.metrics import accuracy_score, balanced_accuracy_score, confusion_matrix, precision_recall_fscore_support

def count_presence_metrics(y_true: np.ndarray, y_pred: np.ndarray) -> dict[str, float | int]:
    mask = np.isfinite(y_true) & np.isfinite(y_pred)
    actual, predicted = (y_true[mask] > 0).astype(int), (y_pred[mask] >= 0.5).astype(int)
    tn, fp, fn, tp = (int(x) for x in confusion_matrix(actual, predicted, labels=[0, 1]).ravel())
    precision, recall, f1, _ = precision_recall_fscore_support(actual, predicted, average="binary", zero_division=0)
    return {"accuracy": float(accuracy_score(actual, predicted)), "precision": float(precision), "recall": float(recall), "f1": float(f1), "balanced_accuracy": float(balanced_accuracy_score(actual, predicted)), "specificity": float(tn / (tn + fp)) if tn + fp else 0.0, "tn": tn, "fp": fp, "fn": fn, "tp": tp, "positive_support": int(actual.sum()), "negative_support": int((actual == 0).sum()), "support": int(len(actual))}
