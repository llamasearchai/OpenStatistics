"""Configuration access helpers."""

from __future__ import annotations

import os
from dataclasses import dataclass


@dataclass
class Settings:
    debug: bool = bool(int(os.environ.get("OPENSTATS_DEBUG", "0")))


def load_settings() -> Settings:
    return Settings()
