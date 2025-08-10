"""Reporting helpers for experiment results."""

from __future__ import annotations

from dataclasses import asdict
from typing import Iterable

from ..core.experiment import Summary, ab_test_summary


def ab_report(control: Iterable[float], treatment: Iterable[float]) -> dict:
    s: Summary = ab_test_summary(control, treatment)
    d = asdict(s)
    d["lift"] = s.diff
    return d
