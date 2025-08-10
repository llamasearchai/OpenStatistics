"""Datasette integration utilities.

Provides a helper to create a Datasette app with in-memory SQLite db to expose
summary tables if the dependency is present.
"""

from __future__ import annotations

from typing import Any, Dict, Iterable, List, Optional, Tuple

from ..core.exceptions import DependencyUnavailableError
from ..core.statistics import mean


def create_datasette_app(rows: Iterable[Tuple[str, float]], db_name: str = "stats"):
    try:
        import sqlite_utils  # type: ignore
        import datasette  # type: ignore
    except Exception as exc:  # pragma: no cover - optional
        raise DependencyUnavailableError("datasette/sqlite-utils not installed") from exc

    # Build in-memory SQLite database with a simple table
    conn = sqlite_utils.Database(memory=True)  # type: ignore[attr-defined]
    table = conn["metrics"]  # type: ignore[index]
    table.insert_all([{"name": n, "value": float(v)} for (n, v) in rows])
    # derive an aggregate table
    avg = mean([v for _, v in rows]) if rows else 0.0
    conn["summary"].insert({"count": table.count, "avg": avg})  # type: ignore[index]
    # Construct Datasette app from the connection
    return datasette.app([conn], metadata={"title": "OpenStatistics Datasette"})


