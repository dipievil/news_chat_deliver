"""Test fixtures for News Chat Deliver."""

from __future__ import annotations

from pathlib import Path
import sys

import pytest

PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from news_chat_deliver.migrations import init_db


@pytest.fixture()
def db_path(tmp_path: Path) -> Path:
    """Return an initialized SQLite database path for tests."""
    path = tmp_path / "news.db"
    init_db(path)
    return path
