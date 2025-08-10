"""Simple synchronous pipelines for data preparation."""

from __future__ import annotations

from typing import Callable, Iterable, List


def apply_pipeline(values: Iterable[float], steps: List[Callable[[Iterable[float]], Iterable[float]]]):
    data: Iterable[float] = values
    for step in steps:
        data = step(data)
    return list(float(v) for v in data)
