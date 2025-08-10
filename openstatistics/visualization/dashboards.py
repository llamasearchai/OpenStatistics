"""Simple text dashboards (framework-agnostic) to keep dependencies low."""

from __future__ import annotations

from typing import Dict


def text_summary(metrics: Dict[str, float]) -> str:
    lines = ["Dashboard Summary:"]
    for key in sorted(metrics.keys()):
        lines.append(f"- {key}: {metrics[key]:.6f}")
    return "\n".join(lines)
