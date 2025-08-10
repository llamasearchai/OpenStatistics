"""General purpose helper utilities."""

from __future__ import annotations

from typing import Generator, Iterable, List, Sequence, TypeVar

T = TypeVar("T")


def chunked(items: Sequence[T] | Iterable[T], size: int) -> List[List[T]]:
    if size <= 0:
        raise ValueError("size must be positive")
    buffer: List[T] = []
    chunks: List[List[T]] = []
    for item in items:
        buffer.append(item)
        if len(buffer) == size:
            chunks.append(buffer)
            buffer = []
    if buffer:
        chunks.append(buffer)
    return chunks
