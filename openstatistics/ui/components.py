"""UI components (minimal) to avoid heavy web dependencies."""

from __future__ import annotations


def card(title: str, body: str) -> str:
    return f"=== {title} ===\n{body}"
