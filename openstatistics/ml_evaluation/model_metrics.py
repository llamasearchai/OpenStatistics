"""ML evaluation metrics built on top of core evaluation utils."""

from __future__ import annotations

from typing import Iterable

from ..core.evaluation import mean_absolute_error, mean_squared_error, precision_recall_f1


def regression_summary(y_true: Iterable[float], y_pred: Iterable[float]) -> dict:
    return {
        "mae": mean_absolute_error(y_true, y_pred),
        "mse": mean_squared_error(y_true, y_pred),
    }


def classification_summary(y_true: Iterable[int], y_pred: Iterable[int]) -> dict:
    p, r, f1 = precision_recall_f1(y_true, y_pred)
    return {"precision": p, "recall": r, "f1": f1}
