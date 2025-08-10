"""Model and system evaluation primitives.

Provides micro-metrics for binary classification and regression that are often
used in experiment analysis and ML benchmarking.
"""

from __future__ import annotations

from typing import Iterable, List, Tuple

from .exceptions import InvalidInputError
from .statistics import mean


def _to_float_list(values: Iterable[float]) -> List[float]:
    try:
        return [float(v) for v in values]
    except Exception as exc:  # pragma: no cover - defensive
        raise InvalidInputError("Values must be numeric and iterable") from exc


def accuracy(y_true: Iterable[int], y_pred: Iterable[int]) -> float:
    yt = [int(v) for v in y_true]
    yp = [int(v) for v in y_pred]
    if len(yt) == 0 or len(yt) != len(yp):
        raise InvalidInputError("y_true and y_pred must be same non-zero length")
    correct = sum(1 for a, b in zip(yt, yp) if a == b)
    return correct / len(yt)


def precision_recall_f1(y_true: Iterable[int], y_pred: Iterable[int], positive_label: int = 1) -> Tuple[float, float, float]:
    yt = [int(v) for v in y_true]
    yp = [int(v) for v in y_pred]
    if len(yt) == 0 or len(yt) != len(yp):
        raise InvalidInputError("y_true and y_pred must be same non-zero length")
    tp = sum(1 for a, b in zip(yt, yp) if a == positive_label and b == positive_label)
    fp = sum(1 for a, b in zip(yt, yp) if a != positive_label and b == positive_label)
    fn = sum(1 for a, b in zip(yt, yp) if a == positive_label and b != positive_label)
    precision = tp / (tp + fp) if (tp + fp) > 0 else 0.0
    recall = tp / (tp + fn) if (tp + fn) > 0 else 0.0
    f1 = 2 * precision * recall / (precision + recall) if (precision + recall) > 0 else 0.0
    return precision, recall, f1


def mean_absolute_error(y_true: Iterable[float], y_pred: Iterable[float]) -> float:
    yt = _to_float_list(y_true)
    yp = _to_float_list(y_pred)
    if len(yt) == 0 or len(yt) != len(yp):
        raise InvalidInputError("y_true and y_pred must be same non-zero length")
    return mean(abs(a - b) for a, b in zip(yt, yp))


def mean_squared_error(y_true: Iterable[float], y_pred: Iterable[float]) -> float:
    yt = _to_float_list(y_true)
    yp = _to_float_list(y_pred)
    if len(yt) == 0 or len(yt) != len(yp):
        raise InvalidInputError("y_true and y_pred must be same non-zero length")
    return mean((a - b) ** 2 for a, b in zip(yt, yp))
