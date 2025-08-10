"""Simple in-memory event tracker."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, List


@dataclass
class Event:
    name: str
    value: float


class Tracker:
    def __init__(self) -> None:
        self.events: List[Event] = []

    def log(self, name: str, value: float) -> None:
        self.events.append(Event(name=name, value=float(value)))

    def sums(self) -> Dict[str, float]:
        totals: Dict[str, float] = {}
        for e in self.events:
            totals[e.name] = totals.get(e.name, 0.0) + e.value
        return totals
