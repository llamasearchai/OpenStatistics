"""Integration with the `llm` CLI and Python API if present.

This uses lazy imports so the package is optional.
"""

from __future__ import annotations

from typing import Optional

from ..core.exceptions import DependencyUnavailableError


def llm_complete(prompt: str, model: Optional[str] = None) -> str:
    try:
        import llm  # type: ignore
    except Exception as exc:  # pragma: no cover - optional
        raise DependencyUnavailableError("llm package not installed") from exc

    m = llm.get_model(model) if model else llm.get_default_model()
    resp = m.prompt(prompt)
    # The llm API has both sync/async variants; support a minimal sync path
    text = getattr(resp, "text", None)
    if text is None:  # pragma: no cover - defensive against API drift
        text = str(resp)
    return text


