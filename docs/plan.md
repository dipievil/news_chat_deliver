# Development Plan - News Chat Deliver

## Overview

System that searches news by topic using Google Search, sends items for user approval via Telegram, and publishes to configured channels. Each publish or rejection is recorded in SQLite.

## Assumptions

- Language: Python
- Default messenger: Telegram
- Sources: Google search results
- Collection frequency: every 1 hour (cron)
- Database: SQLite

## Goals

- Search news by topic with light scraping
- Approve or discard news via a bot with menus
- Publish approved news to the selected channel
- Record logs and history in SQLite

## Non-goals

- Full web interface
- Automated curation by ML
- Collaborative news editing

## Architecture

Main components:

- Scheduler: triggers collection by topic
- Scraper: queries Google and extracts results
- Normalizer: standardizes title, summary, url, date
- Deduplicator: prevents repeats by hash and url
- Telegram Bot: sends news and receives approval
- Publisher: posts to the channel
- DB: stores news, approvals, logs

## Main flow

1. Cron runs every 1 hour
2. Scraper searches Google by topic
3. Normalizer standardizes data
4. Deduplicator removes duplicate items
5. Bot sends news to the user
6. User approves or discards
7. Publisher posts to the selected channel
8. DB records approval and log

## Data model (SQLite)

Suggested tables:

- users: id, name, telegram_id
- topics: id, user_id, query, enabled
- channels: id, user_id, type, config_json
- news: id, topic_id, title, url, summary, hash, published_at
- approvals: id, news_id, user_id, status, decided_at
- logs: id, event, payload, created_at

## Diagrams

### Flow (high level)

```mermaid
flowchart TD
    Cron[CRON 1h] --> Search[Google Search]
    Search --> Scrape[Scraper]
    Scrape --> Normalize[Normalize]
    Normalize --> Dedupe[Deduplicate]
    Dedupe --> Notify[Telegram Bot]
    Notify -->|Approve| Publish[Publish]
    Notify -->|Discard| Drop[Discard]
    Publish --> Log[SQLite Log]
    Drop --> Log
```

### Approval sequence

```mermaid
sequenceDiagram
    participant Scheduler
    participant Scraper
    participant DB
    participant Bot
    participant User
    participant Channel

    Scheduler->>Scraper: Run job (1h)
    Scraper->>Scraper: Google search + parse
    Scraper->>DB: Store candidate
    Scraper->>Bot: Send news preview
    Bot->>User: Approve/Discard menu
    User->>Bot: Approve
    Bot->>Channel: Post news
    Bot->>DB: Save approval + log
```

## Roadmap (stories, no dates)

- As a user, I want to register topics and receive news by subject.
- As a user, I want to define a communication channel with the system.
- As a user, I want to receive a news summary along with the title and link.
- As a user, I want to approve or discard news through my chosen channel.
- As a user, I want to choose the publishing channel per topic.
- As a system, I want to avoid repeated news.
- As a user, I want to publish to multiple channels.
- As a user, I want to adjust collection frequency per topic.
- As an operator, I want basic logs and metrics.
- As a system, I want to avoid Google abuse or blocking issues.
- As a user, I want to receive critical failure notifications.
- As a user, I want to register keywords to filter unwanted news.
- As a user, I want to register trusted sources to prioritize news.
- As an operator, I want to run the system via docker-compose for easier deployment.
- As an operator, I want to connect a notification system (e.g., email, Slack, Gotify) for critical alerts.

## Technical considerations

- Google scraping may require user-agent rotation and delays.
- Deduplication by title+url hash.
- Per-user settings stored as JSON in SQLite.
- Prefer a bot library with menu and callback support.
