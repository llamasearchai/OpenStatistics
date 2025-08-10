"""Optional integrations with external tools and SDKs."""

from .llm import llm_complete
from .openai_agents import AgentRunner
from .datasette_integration import create_datasette_app
from .sqlite_support import upsert_rows

__all__ = [
    "llm_complete",
    "AgentRunner",
    "create_datasette_app",
    "upsert_rows",
]


