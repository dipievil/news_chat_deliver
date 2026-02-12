"""Tests for topic registration flow."""

from __future__ import annotations

import pytest

from news_chat_deliver.repositories import UserRepository
from news_chat_deliver.services import TopicService


def test_register_and_list_topics(db_path) -> None:
    user_repo = UserRepository(db_path)
    user = user_repo.create(name="Alice", telegram_id="123")

    service = TopicService(db_path)
    created = service.register_topic(user_id=user.id, query="AI news")

    topics = list(service.list_topics(user_id=user.id))

    assert created.id == topics[0].id
    assert topics[0].query == "AI news"
    assert topics[0].enabled is True


def test_register_topic_requires_user(db_path) -> None:
    service = TopicService(db_path)

    with pytest.raises(ValueError, match="User 999 does not exist"):
        service.register_topic(user_id=999, query="AI news")


def test_register_topic_requires_query(db_path) -> None:
    user_repo = UserRepository(db_path)
    user = user_repo.create(name="Alice", telegram_id=None)

    service = TopicService(db_path)

    with pytest.raises(ValueError, match="Topic query cannot be empty"):
        service.register_topic(user_id=user.id, query="  ")
