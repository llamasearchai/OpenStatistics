"""Simple power/size calculations using normal approximations."""

from __future__ import annotations

import math
from statistics import NormalDist
from typing import Tuple

from ..core.exceptions import InvalidInputError


def sample_size_for_mean(delta: float, stddev: float, alpha: float = 0.05, power: float = 0.8) -> int:
    """Approximate per-arm sample size for detecting mean difference delta.

    Uses normal approximation; suitable for planning not exact inference.
    """
    if stddev <= 0 or delta <= 0:
        raise InvalidInputError("stddev and delta must be positive")
    if not (0 < alpha < 1 and 0 < power < 1):
        raise InvalidInputError("alpha and power must be in (0, 1)")
    # z-scores for two-sided test using NormalDist inverse CDF
    z_alpha = NormalDist().inv_cdf(1 - alpha / 2)
    z_beta = NormalDist().inv_cdf(power)
    n = 2 * ((z_alpha + z_beta) * stddev / delta) ** 2
    return max(2, int(math.ceil(n)))


def sample_size_for_proportion(p: float, delta: float, alpha: float = 0.05, power: float = 0.8) -> int:
    if not (0 < p < 1) or delta <= 0:
        raise InvalidInputError("p in (0,1) and delta>0 required")
    z_alpha = NormalDist().inv_cdf(1 - alpha / 2)
    z_beta = NormalDist().inv_cdf(power)
    q = 1 - p
    var = 2 * p * q
    n = ((z_alpha + z_beta) ** 2) * var / (delta**2)
    return max(2, int(math.ceil(n)))
