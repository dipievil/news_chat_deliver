"""Data access layer."""

from __future__ import annotations

from pathlib import Path
from typing import Iterable, Optional

from news_chat_deliver.db import get_connection
from news_chat_deliver.models import News, Topic, User


class UserRepository:
    def __init__(self, db_path: Path) -> None:
        self._db_path = db_path

    def create(self, name: str, telegram_id: Optional[str]) -> User:
        with get_connection(self._db_path) as connection:
            cursor = connection.execute(
                "INSERT INTO users(name, telegram_id) VALUES(?, ?)",
                (name, telegram_id),
            )
            user_id = cursor.lastrowid

            row = connection.execute(
                "SELECT id, name, telegram_id FROM users WHERE id = ?",
                (user_id,),
            ).fetchone()

        if row is None:
            raise RuntimeError("Failed to create user")

        return User(id=row["id"], name=row["name"], telegram_id=row["telegram_id"])

    def get_by_id(self, user_id: int) -> Optional[User]:
        with get_connection(self._db_path) as connection:
            row = connection.execute(
                "SELECT id, name, telegram_id FROM users WHERE id = ?",
                (user_id,),
            ).fetchone()

        if row is None:
            return None

        return User(id=row["id"], name=row["name"], telegram_id=row["telegram_id"])


class TopicRepository:
    def __init__(self, db_path: Path) -> None:
        self._db_path = db_path

    def create(self, user_id: int, query: str, enabled: bool) -> Topic:
        with get_connection(self._db_path) as connection:
            cursor = connection.execute(
                "INSERT INTO topics(user_id, query, enabled) VALUES(?, ?, ?)",
                (user_id, query, 1 if enabled else 0),
            )
            topic_id = cursor.lastrowid

            row = connection.execute(
                "SELECT id, user_id, query, enabled FROM topics WHERE id = ?",
                (topic_id,),
            ).fetchone()

        if row is None:
            raise RuntimeError("Failed to create topic")

        return Topic(
            id=row["id"],
            user_id=row["user_id"],
            query=row["query"],
            enabled=bool(row["enabled"]),
        )

    def list_by_user(self, user_id: int) -> Iterable[Topic]:
        with get_connection(self._db_path) as connection:
            rows = connection.execute(
                "SELECT id, user_id, query, enabled FROM topics WHERE user_id = ?",
                (user_id,),
            ).fetchall()

        return [
            Topic(
                id=row["id"],
                user_id=row["user_id"],
                query=row["query"],
                enabled=bool(row["enabled"]),
            )
            for row in rows
        ]

    def list_active(self) -> Iterable[Topic]:
        with get_connection(self._db_path) as connection:
            rows = connection.execute(
                "SELECT id, user_id, query, enabled FROM topics WHERE enabled = 1"
            ).fetchall()

        return [
            Topic(
                id=row["id"],
                user_id=row["user_id"],
                query=row["query"],
                enabled=bool(row["enabled"]),
            )
            for row in rows
        ]


class NewsRepository:
    def __init__(self, db_path: Path) -> None:
        self._db_path = db_path

    def create(
        self,
        topic_id: int,
        title: str,
        url: str,
        summary: Optional[str],
        news_hash: str,
        published_at: Optional[str],
    ) -> News:
        with get_connection(self._db_path) as connection:
            cursor = connection.execute(
                """
                INSERT INTO news(topic_id, title, url, summary, hash, published_at)
                VALUES(?, ?, ?, ?, ?, ?)
                """,
                (topic_id, title, url, summary, news_hash, published_at),
            )
            news_id = cursor.lastrowid

            row = connection.execute(
                """
                SELECT id, topic_id, title, url, summary, hash, published_at
                FROM news
                WHERE id = ?
                """,
                (news_id,),
            ).fetchone()

        if row is None:
            raise RuntimeError("Failed to create news")

        return News(
            id=row["id"],
            topic_id=row["topic_id"],
            title=row["title"],
            url=row["url"],
            summary=row["summary"],
            hash=row["hash"],
            published_at=row["published_at"],
        )

    def list_for_user(self, user_id: int) -> Iterable[News]:
        with get_connection(self._db_path) as connection:
            rows = connection.execute(
                """
                SELECT news.id, news.topic_id, news.title, news.url, news.summary,
                       news.hash, news.published_at
                FROM news
                JOIN topics ON news.topic_id = topics.id
                WHERE topics.user_id = ?
                ORDER BY news.created_at DESC
                """,
                (user_id,),
            ).fetchall()

        return [
            News(
                id=row["id"],
                topic_id=row["topic_id"],
                title=row["title"],
                url=row["url"],
                summary=row["summary"],
                hash=row["hash"],
                published_at=row["published_at"],
            )
            for row in rows
        ]
