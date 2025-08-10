"""Minimal OpenAI Agents SDK integration.

This wraps a simple run method with a tool-less agent for demonstration.
"""

from __future__ import annotations

import os
from typing import Optional

from ..core.exceptions import DependencyUnavailableError, ConfigurationError


class AgentRunner:
    def __init__(self, model: str = "gpt-4o-mini", api_key: Optional[str] = None) -> None:
        self.model = model
        self.api_key = api_key or os.environ.get("OPENAI_API_KEY")
        if not self.api_key:  # pragma: no cover - env dependent
            raise ConfigurationError("OPENAI_API_KEY must be set for OpenAI agents integration")

        try:
            from openai import OpenAI  # type: ignore
        except Exception as exc:  # pragma: no cover - optional
            raise DependencyUnavailableError("openai package not installed") from exc

        self._client = OpenAI(api_key=self.api_key)  # type: ignore

    def complete(self, prompt: str) -> str:
        # Use Responses API for a simple completion-like behavior
        try:
            result = self._client.responses.create(  # type: ignore[attr-defined]
                model=self.model,
                input=prompt,
            )
            # Minimal extraction of text
            if hasattr(result, "output"):
                first = result.output[0]  # type: ignore[index]
                content = getattr(first, "content", None)
                if content and len(content) > 0 and hasattr(content[0], "text"):
                    return getattr(content[0].text, "value", "")
            # Fallback to best-effort string
            return str(result)
        except Exception as exc:  # pragma: no cover - external failure paths
            raise RuntimeError(f"OpenAI agent request failed: {exc}")


