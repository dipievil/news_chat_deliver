"""Tests for news registration flow."""

from __future__ import annotations

import pytest

from news_chat_deliver.repositories import UserRepository
from news_chat_deliver.services import NewsService, TopicService


def test_add_news_and_list_for_user(db_path) -> None:
    user_repo = UserRepository(db_path)
    user = user_repo.create(name="Alice", telegram_id=None)

    topic_service = TopicService(db_path)
    topic = topic_service.register_topic(user_id=user.id, query="AI news")

    news_service = NewsService(db_path)
    created = news_service.add_news(
        topic_id=topic.id,
        title="Sample",
        url="https://example.com",
        summary="Short summary",
        published_at=None,
    )

    items = list(news_service.list_for_user(user_id=user.id))

    assert created.id == items[0].id
    assert items[0].title == "Sample"
    assert items[0].url == "https://example.com"
    assert items[0].summary == "Short summary"
    assert len(items[0].hash) == 64


def test_add_news_requires_title_and_url(db_path) -> None:
    news_service = NewsService(db_path)

    with pytest.raises(ValueError, match="News title and url are required"):
        news_service.add_news(
            topic_id=1,
            title="",
            url="",
            summary=None,
            published_at=None,
        )
