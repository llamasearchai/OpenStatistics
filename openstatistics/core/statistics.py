"""Core statistical utilities with zero heavy dependencies.

Only Python's standard library and minimal math are used to keep the package
lightweight and easy to deploy in constrained environments.
"""

from __future__ import annotations

import math
from typing import Iterable, List, Sequence, Tuple

from .exceptions import InvalidInputError, NotEnoughDataError


def _to_list(values: Iterable[float]) -> List[float]:
    try:
        result = [float(v) for v in values]
    except Exception as exc:  # pragma: no cover - defensive
        raise InvalidInputError("Values must be numeric and iterable") from exc
    if len(result) == 0:
        raise NotEnoughDataError("At least one value is required")
    return result


def mean(values: Iterable[float]) -> float:
    data = _to_list(values)
    return sum(data) / len(data)


def variance(values: Iterable[float], *, ddof: int = 1) -> float:
    data = _to_list(values)
    if len(data) - ddof <= 0:
        raise NotEnoughDataError("Not enough data to compute variance")
    m = mean(data)
    return sum((x - m) ** 2 for x in data) / (len(data) - ddof)


def stddev(values: Iterable[float], *, ddof: int = 1) -> float:
    return math.sqrt(variance(values, ddof=ddof))


def covariance(x: Iterable[float], y: Iterable[float], *, ddof: int = 1) -> float:
    xs = _to_list(x)
    ys = _to_list(y)
    if len(xs) != len(ys):
        raise InvalidInputError("x and y must have the same length")
    if len(xs) - ddof <= 0:
        raise NotEnoughDataError("Not enough paired data to compute covariance")
    mx = mean(xs)
    my = mean(ys)
    return sum((a - mx) * (b - my) for a, b in zip(xs, ys)) / (len(xs) - ddof)


def correlation(x: Iterable[float], y: Iterable[float]) -> float:
    xs = _to_list(x)
    ys = _to_list(y)
    if len(xs) != len(ys):
        raise InvalidInputError("x and y must have the same length")
    sx = stddev(xs)
    sy = stddev(ys)
    if sx == 0 or sy == 0:
        raise InvalidInputError("Standard deviation of inputs must be non-zero")
    return covariance(xs, ys) / (sx * sy)


def two_sample_ttest(a: Iterable[float], b: Iterable[float], *, equal_var: bool = True) -> Tuple[float, float]:
    """Compute Welch's or Student's t-test for two independent samples.

    Returns (t_statistic, degrees_of_freedom).
    p-values are left to consumers to compute if desired to avoid heavy deps.
    """
    x = _to_list(a)
    y = _to_list(b)
    if len(x) < 2 or len(y) < 2:
        raise NotEnoughDataError("Need at least two observations in each sample")

    mx, my = mean(x), mean(y)
    vx, vy = variance(x), variance(y)
    nx, ny = len(x), len(y)

    if equal_var:
        # Pooled variance
        sp2 = ((nx - 1) * vx + (ny - 1) * vy) / (nx + ny - 2)
        t_stat = (mx - my) / math.sqrt(sp2 * (1 / nx + 1 / ny))
        df = nx + ny - 2
        return t_stat, float(df)

    # Welch's t-test
    denom = math.sqrt(vx / nx + vy / ny)
    if denom == 0:
        raise InvalidInputError("Pooled standard error is zero; samples may be identical")
    t_stat = (mx - my) / denom
    df_num = (vx / nx + vy / ny) ** 2
    df_den = (vx * vx) / (nx * nx * (nx - 1)) + (vy * vy) / (ny * ny * (ny - 1))
    df = df_num / df_den
    return t_stat, float(df)


def proportion_ztest(successes: int, trials: int, p0: float) -> Tuple[float, float]:
    """One-sample proportion z-test against null proportion p0.

    Returns (z_statistic, standard_error)
    """
    if trials <= 0:
        raise InvalidInputError("trials must be positive")
    if not (0 <= successes <= trials):
        raise InvalidInputError("successes must be in [0, trials]")
    if not (0 < p0 < 1):
        raise InvalidInputError("p0 must be in (0, 1)")
    phat = successes / trials
    se = math.sqrt(p0 * (1 - p0) / trials)
    if se == 0:  # pragma: no cover - unreachable with valid inputs
        raise InvalidInputError("Standard error is zero; invalid inputs")
    z = (phat - p0) / se
    return z, se
