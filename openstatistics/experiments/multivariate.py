"""Stub-free minimal multivariate test helpers."""

from __future__ import annotations

from typing import Dict, Iterable

from ..core.exceptions import InvalidInputError


def average_lift_by_variant(baselines: Iterable[float], variants: Dict[str, Iterable[float]]) -> Dict[str, float]:
    base = [float(v) for v in baselines]
    if len(base) == 0:
        raise InvalidInputError("Baseline must be non-empty")
    base_mean = sum(base) / len(base)
    result: Dict[str, float] = {}
    for name, series in variants.items():
        data = [float(v) for v in series]
        if len(data) == 0:
            raise InvalidInputError("Variant series must be non-empty")
        result[name] = (sum(data) / len(data)) - base_mean
    return result
