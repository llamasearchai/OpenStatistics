"""Simple safety evaluations helpers."""

from __future__ import annotations

from typing import Iterable


def toxic_rate(scores: Iterable[float], threshold: float = 0.5) -> float:
    values = [float(v) for v in scores]
    if not values:  # pragma: no cover - trivial branch
        return 0.0
    return sum(1 for v in values if v >= threshold) / len(values)
