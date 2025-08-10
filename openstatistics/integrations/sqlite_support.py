"""sqlite-utils helpers."""

from __future__ import annotations

from typing import Iterable, Mapping

from ..core.exceptions import DependencyUnavailableError


def upsert_rows(table_name: str, rows: Iterable[Mapping[str, object]], pk: str = "id") -> int:
    try:
        import sqlite_utils  # type: ignore
    except Exception as exc:  # pragma: no cover - optional
        raise DependencyUnavailableError("sqlite-utils not installed") from exc
    db = sqlite_utils.Database(memory=True)  # type: ignore[attr-defined]
    table = db[table_name]  # type: ignore[index]
    table.upsert_all(list(rows), pk=pk)
    return table.count


