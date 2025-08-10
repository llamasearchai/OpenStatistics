"""Streaming-friendly incremental statistics."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass
class OnlineMean:
    count: int = 0
    mean: float = 0.0

    def update(self, value: float) -> None:
        self.count += 1
        delta = value - self.mean
        self.mean += delta / self.count
