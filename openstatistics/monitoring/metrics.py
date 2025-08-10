"""Simple rolling metrics for monitoring."""

from __future__ import annotations

from collections import deque
from typing import Deque, Iterable


class RollingAverage:
    def __init__(self, window: int = 100):
        if window <= 0:
            raise ValueError("window must be positive")
        self.window: int = window
        self.values: Deque[float] = deque(maxlen=window)

    def add(self, value: float) -> None:
        self.values.append(float(value))

    def value(self) -> float:
        if not self.values:
            return 0.0
        return sum(self.values) / len(self.values)
