"""Domain models."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Optional


@dataclass(frozen=True)
class User:
    id: int
    name: str
    telegram_id: Optional[str]


@dataclass(frozen=True)
class Topic:
    id: int
    user_id: int
    query: str
    enabled: bool


@dataclass(frozen=True)
class News:
    id: int
    topic_id: int
    title: str
    url: str
    summary: Optional[str]
    hash: str
    published_at: Optional[str]
