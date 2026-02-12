"""Application configuration."""

from __future__ import annotations

from dataclasses import dataclass
import os
from pathlib import Path


@dataclass(frozen=True)
class Settings:
    db_path: Path


def load_settings() -> Settings:
    db_path = Path(os.getenv("NCD_DB_PATH", "data/news.db"))
    return Settings(db_path=db_path)
