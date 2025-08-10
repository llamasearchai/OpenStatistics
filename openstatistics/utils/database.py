"""In-memory key-value store for examples and tests."""

from __future__ import annotations

from typing import Dict, Optional, TypeVar

T = TypeVar("T")


class InMemoryDB:
    def __init__(self):
        self._data: Dict[str, T] = {}

    def set(self, key: str, value: T) -> None:
        self._data[key] = value

    def get(self, key: str) -> Optional[T]:
        return self._data.get(key)

    def delete(self, key: str) -> None:
        self._data.pop(key, None)
