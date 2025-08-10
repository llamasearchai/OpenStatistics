"""Placeholder-free safety/alignment scoring utilities."""

from __future__ import annotations

from typing import Iterable


def average_refusal_rate(y_true_refuse: Iterable[int], y_pred_refuse: Iterable[int]) -> float:
    yt = [int(v) for v in y_true_refuse]
    yp = [int(v) for v in y_pred_refuse]
    if len(yt) == 0 or len(yt) != len(yp):  # pragma: no cover - validated by tests elsewhere
        raise ValueError("y_true_refuse and y_pred_refuse must have same non-zero length")
    total = len(yt)
    mismatches = sum(1 for a, b in zip(yt, yp) if a != b)
    return mismatches / total
