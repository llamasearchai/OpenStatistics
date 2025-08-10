"""Interactive helpers with zero heavy runtime requirements."""

from __future__ import annotations

from typing import Iterable, List


def bin_values(values: Iterable[float], bins: int = 10) -> List[int]:
    data = [float(v) for v in values]
    if bins <= 0:
        bins = 10
    if not data:
        return [0] * bins
    lo, hi = min(data), max(data)
    if lo == hi:
        counts = [0] * bins
        counts[-1] = len(data)
        return counts
    width = (hi - lo) / bins
    counts = [0] * bins
    for v in data:
        idx = int((v - lo) / width)
        if idx == bins:
            idx -= 1
        counts[idx] += 1
    return counts
