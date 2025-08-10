"""Lightweight plotting utilities.

These functions are written to work even without optional viz dependencies,
raising a clear error that can be caught by callers.
"""

from __future__ import annotations

from typing import Iterable

from ..core.exceptions import DependencyUnavailableError


def _require_matplotlib():
    try:
        import matplotlib.pyplot as plt  # type: ignore
    except Exception as exc:  # pragma: no cover - optional dependency
        raise DependencyUnavailableError(
            "matplotlib is required for plotting. Install via 'pip install openstatistics[viz]'"
        ) from exc
    return plt


def histogram(values: Iterable[float], bins: int = 10, title: str | None = None):
    plt = _require_matplotlib()
    data = [float(v) for v in values]
    fig, ax = plt.subplots()
    ax.hist(data, bins=bins, edgecolor="black")
    if title:
        ax.set_title(title)
    ax.set_xlabel("Value")
    ax.set_ylabel("Frequency")
    return fig, ax
