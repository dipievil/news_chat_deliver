# News Chat Deliver

System that searches news by topic using Google Search, sends items for user approval, and publishes to configured channels. The whole tool works on chat and runs on a container.

## Features

- Search news by topic with light scraping.
- Approve or discard news via a bot with menus.
- Publish approved news to the selected channel.
- Record logs and history in SQLite.

## Architecture

Main components:

- `Scheduler`: triggers collection by topic.
- `Scraper`: queries Google and extracts results.
- `Normalizer`: standardizes title, summary, url, date.
- `Deduplicator`: prevents repeats by hash and url.
- `Bot`: sends news and receives approval.
- `Publisher`: posts to the channel.
- `SQLite DB`: stores news, approvals, and logs.

## Local Setup

1. Create virtual environment:

    ```bash
    python -m venv .venv
    ```

2. Activate environment and install dependencies:

    ```bash
    pip install -r requirements.txt
    ```

3. Configure environment variables in `.env` (never commit secrets):
    - `TELEGRAM_BOT_TOKEN`
    - other API tokens/keys as needed

## CLI Quickstart

Initialize the SQLite database and register a user/topic:

```bash
python -m news_chat_deliver init-db
python -m news_chat_deliver users add --name "Alice" --telegram-id "123456"
python -m news_chat_deliver topics add --user-id 1 --query "ai news"
python -m news_chat_deliver topics list --user-id 1
```

Add a news item to a topic and list the user's feed:

```bash
python -m news_chat_deliver news add --topic-id 1 --title "Sample" --url "https://example.com"
python -m news_chat_deliver news list --user-id 1
```

## Main flow

1. Cron runs every 1 hour.
2. Scraper searches Google by topic.
3. Normalizer standardizes data.
4. Deduplicator removes duplicate items.
5. Bot sends news to the user.
6. User approves or discards.
7. Publisher posts to the selected channel.
8. SQLite DB records approval and log.

## Data model (SQLite)

Tables:

- `users`: id, name, telegram_id
- `topics`: id, user_id, query, enabled
- `channels`: id, user_id, type, config_json
- `news`: id, topic_id, title, url, summary, hash, published_at
- `approvals`: id, news_id, user_id, status, decided_at
- `logs`: id, event, payload, created_at

## Roadmap (stories)

- As a system, _I want to search news by topic using Google Search_.
- As a user, _I want to register topics and receive news by subject_.
- As a user, _I want to configure the system via chat_.
- As a system, _I want to store settings on a json file_.
- As a user, _I want to define a communication channel with the system_.
- As a user, _I want to receive a news summary along with the title and link_.
- As a user, _I want to approve or discard news through my chosen channel_.
- As a user, _I want to choose the publishing channel per topic_.
- As a system, _I want to avoid repeated news_.
- As a user, _I want to publish to multiple channels_.
- As a user, _I want to adjust collection frequency per topic_.
- As an operator, _I want basic logs and metrics_.
- As a system, _I want to avoid Google abuse or blocking issues_.
- As a user, _I want to receive critical failure notifications_.
- As a user, _I want to register keywords to filter unwanted news_.
- As a user, _I want to register trusted sources to prioritize news_.

## Technical considerations

- Google scraping may require user-agent rotation and delays.
- Deduplication by title+url hash.
- Per-user settings stored as JSON in SQLite.
- Prefer a bot library with menu and callback support.
