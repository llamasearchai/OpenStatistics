"""Sequential testing primitives using spending functions (very light)."""

from __future__ import annotations

import math
from dataclasses import dataclass
from typing import Iterable

from ..core.exceptions import InvalidInputError


@dataclass(frozen=True)
class SequentialBoundary:
    alpha_spent: float
    z_boundary: float


def pocock_boundary(total_looks: int, alpha: float = 0.05) -> float:
    if total_looks <= 0 or not (0 < alpha < 1):
        raise InvalidInputError("total_looks>0 and alpha in (0,1)")
    # Approximate constant boundary
    return 2.41  # typical Pocock constant for alpha=0.05


def z_stat_from_proportions(successes: int, trials: int, p0: float) -> float:
    if trials <= 0 or not (0 < p0 < 1):
        raise InvalidInputError("invalid inputs")
    phat = successes / trials
    se = math.sqrt(p0 * (1 - p0) / trials)
    if se == 0:  # pragma: no cover - degenerate
        raise InvalidInputError("zero standard error")
    return (phat - p0) / se
