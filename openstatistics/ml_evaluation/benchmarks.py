"""Micro-benchmark harness to compare simple models' metrics."""

from __future__ import annotations

from typing import Callable, Dict, Iterable

from .model_metrics import classification_summary, regression_summary


def benchmark_classifiers(
    y_true: Iterable[int],
    predictions_by_model: Dict[str, Iterable[int]],
) -> Dict[str, dict]:
    return {name: classification_summary(y_true, yhat) for name, yhat in predictions_by_model.items()}


def benchmark_regressors(
    y_true: Iterable[float],
    predictions_by_model: Dict[str, Iterable[float]],
) -> Dict[str, dict]:
    return {name: regression_summary(y_true, yhat) for name, yhat in predictions_by_model.items()}
