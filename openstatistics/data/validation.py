"""Lightweight data validation helpers."""

from __future__ import annotations

from typing import Iterable


def assert_same_length(a: Iterable[object], b: Iterable[object]) -> None:
    la = sum(1 for _ in a)
    lb = sum(1 for _ in b)
    if la != lb:
        raise ValueError("Inputs must have the same length")
