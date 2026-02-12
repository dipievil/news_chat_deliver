"""Command-line interface for bootstrapping."""

from __future__ import annotations

import argparse
from pathlib import Path
from typing import Iterable, Optional

from news_chat_deliver.config import load_settings
from news_chat_deliver.migrations import init_db
from news_chat_deliver.repositories import UserRepository
from news_chat_deliver.services import NewsService, TopicService


def _resolve_db_path(cli_db_path: Optional[str]) -> Path:
    if cli_db_path:
        return Path(cli_db_path)

    return load_settings().db_path


def _print_topics(topics: Iterable) -> None:
    for topic in topics:
        status = "enabled" if topic.enabled else "disabled"
        print(f"[{topic.id}] {topic.query} ({status})")


def _print_news(news_items: Iterable) -> None:
    for item in news_items:
        summary = f" - {item.summary}" if item.summary else ""
        print(f"[{item.id}] {item.title} ({item.url}){summary}")


def _handle_init_db(args: argparse.Namespace) -> int:
    init_db(_resolve_db_path(args.db_path))
    print("Database initialized")
    return 0


def _handle_user_add(args: argparse.Namespace) -> int:
    db_path = _resolve_db_path(args.db_path)
    repo = UserRepository(db_path)
    user = repo.create(name=args.name, telegram_id=args.telegram_id)
    print(f"User created with id {user.id}")
    return 0


def _handle_topic_add(args: argparse.Namespace) -> int:
    db_path = _resolve_db_path(args.db_path)
    service = TopicService(db_path)
    topic = service.register_topic(args.user_id, args.query, enabled=not args.disabled)
    print(f"Topic created with id {topic.id}")
    return 0


def _handle_topic_list(args: argparse.Namespace) -> int:
    db_path = _resolve_db_path(args.db_path)
    service = TopicService(db_path)
    topics = service.list_topics(args.user_id)
    _print_topics(topics)
    return 0


def _handle_news_add(args: argparse.Namespace) -> int:
    db_path = _resolve_db_path(args.db_path)
    service = NewsService(db_path)
    news = service.add_news(
        topic_id=args.topic_id,
        title=args.title,
        url=args.url,
        summary=args.summary,
        published_at=args.published_at,
    )
    print(f"News created with id {news.id}")
    return 0


def _handle_news_list(args: argparse.Namespace) -> int:
    db_path = _resolve_db_path(args.db_path)
    service = NewsService(db_path)
    news_items = service.list_for_user(args.user_id)
    _print_news(news_items)
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="news-chat-deliver")
    parser.add_argument("--db-path", help="Path to the SQLite database")

    subparsers = parser.add_subparsers(dest="command", required=True)

    init_parser = subparsers.add_parser("init-db", help="Initialize the database")
    init_parser.set_defaults(func=_handle_init_db)

    user_parser = subparsers.add_parser("users", help="Manage users")
    user_sub = user_parser.add_subparsers(dest="users_command", required=True)

    user_add = user_sub.add_parser("add", help="Create a user")
    user_add.add_argument("--name", required=True)
    user_add.add_argument("--telegram-id")
    user_add.set_defaults(func=_handle_user_add)

    topic_parser = subparsers.add_parser("topics", help="Manage topics")
    topic_sub = topic_parser.add_subparsers(dest="topics_command", required=True)

    topic_add = topic_sub.add_parser("add", help="Register a topic")
    topic_add.add_argument("--user-id", type=int, required=True)
    topic_add.add_argument("--query", required=True)
    topic_add.add_argument("--disabled", action="store_true")
    topic_add.set_defaults(func=_handle_topic_add)

    topic_list = topic_sub.add_parser("list", help="List user topics")
    topic_list.add_argument("--user-id", type=int, required=True)
    topic_list.set_defaults(func=_handle_topic_list)

    news_parser = subparsers.add_parser("news", help="Manage news items")
    news_sub = news_parser.add_subparsers(dest="news_command", required=True)

    news_add = news_sub.add_parser("add", help="Add a news item")
    news_add.add_argument("--topic-id", type=int, required=True)
    news_add.add_argument("--title", required=True)
    news_add.add_argument("--url", required=True)
    news_add.add_argument("--summary")
    news_add.add_argument("--published-at")
    news_add.set_defaults(func=_handle_news_add)

    news_list = news_sub.add_parser("list", help="List news by user topics")
    news_list.add_argument("--user-id", type=int, required=True)
    news_list.set_defaults(func=_handle_news_list)

    return parser


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()
    return args.func(args)
