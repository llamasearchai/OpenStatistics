"""Data processing utilities."""

from __future__ import annotations

from typing import Iterable, List


def standardize(values: Iterable[float]) -> List[float]:
    data = [float(v) for v in values]
    if not data:
        return []
    mu = sum(data) / len(data)
    var = sum((x - mu) ** 2 for x in data) / len(data)
    if var == 0:
        return [0.0 for _ in data]
    std = var**0.5
    return [(x - mu) / std for x in data]
