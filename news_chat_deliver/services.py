"""Business logic for topics and news."""

from __future__ import annotations

from hashlib import sha256
from pathlib import Path
from typing import Iterable, Optional

from news_chat_deliver.models import News, Topic
from news_chat_deliver.repositories import NewsRepository, TopicRepository, UserRepository


class TopicService:
    def __init__(self, db_path: Path) -> None:
        self._users = UserRepository(db_path)
        self._topics = TopicRepository(db_path)

    def register_topic(self, user_id: int, query: str, enabled: bool = True) -> Topic:
        normalized = query.strip()
        if not normalized:
            raise ValueError("Topic query cannot be empty")

        user = self._users.get_by_id(user_id)
        if user is None:
            raise ValueError(f"User {user_id} does not exist")

        return self._topics.create(user_id=user_id, query=normalized, enabled=enabled)

    def list_topics(self, user_id: int) -> Iterable[Topic]:
        user = self._users.get_by_id(user_id)
        if user is None:
            raise ValueError(f"User {user_id} does not exist")

        return self._topics.list_by_user(user_id)


class NewsService:
    def __init__(self, db_path: Path) -> None:
        self._topics = TopicRepository(db_path)
        self._news = NewsRepository(db_path)

    def add_news(
        self,
        topic_id: int,
        title: str,
        url: str,
        summary: Optional[str],
        published_at: Optional[str],
    ) -> News:
        if not title.strip() or not url.strip():
            raise ValueError("News title and url are required")

        news_hash = self._build_news_hash(title=title, url=url)
        return self._news.create(
            topic_id=topic_id,
            title=title.strip(),
            url=url.strip(),
            summary=summary.strip() if summary else None,
            news_hash=news_hash,
            published_at=published_at,
        )

    def list_for_user(self, user_id: int) -> Iterable[News]:
        return self._news.list_for_user(user_id)

    @staticmethod
    def _build_news_hash(title: str, url: str) -> str:
        """Build a stable hash for deduplication."""
        payload = f"{title.strip()}|{url.strip()}".encode("utf-8")
        return sha256(payload).hexdigest()
