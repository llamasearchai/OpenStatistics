"""High-level A/B testing helpers built on core statistics."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Iterable

from ..core.experiment import Summary, ab_test_summary


@dataclass(frozen=True)
class ABResult:
    control_mean: float
    treatment_mean: float
    lift: float
    t_stat: float
    dof: float


def compare(control: Iterable[float], treatment: Iterable[float]) -> ABResult:
    s: Summary = ab_test_summary(control, treatment)
    return ABResult(
        control_mean=s.metric_a,
        treatment_mean=s.metric_b,
        lift=s.diff,
        t_stat=s.t_stat,
        dof=s.dof,
    )
