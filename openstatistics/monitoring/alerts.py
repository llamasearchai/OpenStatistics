"""Alerting primitives."""

from __future__ import annotations


class ThresholdAlert:
    def __init__(self, threshold: float, *, direction: str = "above"):
        if direction not in {"above", "below"}:
            raise ValueError("direction must be 'above' or 'below'")
        self.threshold = float(threshold)
        self.direction = direction

    def triggered(self, value: float) -> bool:
        if self.direction == "above":
            return value > self.threshold
        return value < self.threshold
