"""Experiment analysis helpers (e.g., A/B testing summaries)."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Iterable, Tuple

from .exceptions import InvalidInputError
from .statistics import mean, proportion_ztest, two_sample_ttest


@dataclass(frozen=True)
class Summary:
    metric_a: float
    metric_b: float
    diff: float
    t_stat: float
    dof: float


def ab_test_summary(a: Iterable[float], b: Iterable[float]) -> Summary:
    x = [float(v) for v in a]
    y = [float(v) for v in b]
    if len(x) < 2 or len(y) < 2:
        raise InvalidInputError("Need at least two observations per group")
    mx = mean(x)
    my = mean(y)
    t_stat, dof = two_sample_ttest(x, y, equal_var=False)
    return Summary(metric_a=mx, metric_b=my, diff=my - mx, t_stat=t_stat, dof=dof)


def proportion_lift(successes_a: int, trials_a: int, successes_b: int, trials_b: int) -> Tuple[float, float, float, float]:
    """Compute conversion rates and z-stats for each arm vs baseline p0.

    Returns (rate_a, rate_b, z_a, z_b) where z_a, z_b are z against pooled p0.
    """
    if min(trials_a, trials_b) <= 0:
        raise InvalidInputError("trials must be positive")
    if not (0 <= successes_a <= trials_a and 0 <= successes_b <= trials_b):
        raise InvalidInputError("successes must be within [0, trials]")
    rate_a = successes_a / trials_a
    rate_b = successes_b / trials_b
    pooled = (successes_a + successes_b) / (trials_a + trials_b)
    z_a, _ = proportion_ztest(successes_a, trials_a, pooled)
    z_b, _ = proportion_ztest(successes_b, trials_b, pooled)
    return rate_a, rate_b, z_a, z_b
