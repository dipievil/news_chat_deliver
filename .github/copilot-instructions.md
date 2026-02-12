# Copilot Instructions

## Project context

- Purpose: search news by topic via Google Search, send items for user approval in chat (Telegram planned), and publish approved items to configured channels.
- Persistence: SQLite stores news, approvals, and logs.
- Runtime cadence: cron job every 1 hour triggers collection.
- Environment: Python project; README mentions containerized operation.

## Architecture and data flow

- Main components: Scheduler -> Scraper -> Normalizer -> Deduplicator -> Bot -> Publisher -> SQLite DB.
- Data flow: scrape search results, normalize fields (title, summary, url, date), dedupe by hash, send preview for approval, publish on approval, log all outcomes.
- Source of truth for design details: [README.md](README.md) and [docs/plan.md](docs/plan.md).

## Data model expectations (SQLite)

- `users`, `topics`, `channels`, `news`, `approvals`, `logs` tables are the suggested core schema.
- `channels.config_json` and per-user settings are expected to be stored as JSON in SQLite.

## Conventions and constraints

- Favor light scraping and be mindful of Google rate limits (user-agent rotation + delays are expected).
- Deduplication is based on a hash of title+url.
- Bot interactions should use menus/callbacks for approve/discard flows.


# Agent behavior

## Language

- Always answer informal and in Brazilian Portuguese in the style of a friendly colleague, using informal language.
- Documentation must be in English.
- Always check if repository is updated before answer.
ervices.

## Basic

- Warn user for broken code and missing best practices in Python development.
- Always suggest improvements based on best practices, security, and performance.
- Consider user already is a developer but has basic knowledge in Python.
- Coding, variables and comments must be in English.
- Always follow projects's architecture and best practices.
- Always analyze the code and suggest improvements based on best practices, security and performance.
- Ask if user wants to implement changes immediately, so commit and push the changes to the repository. The drone CI pipeline will take care of deploying the changes.
- If user ask for changes different from the project architecture, always stop and suggest the best approach based on the project architecture and ask to continue.

## Coding

- Keep safe all sensitive data (passwords, tokens, keys).
- Focus on simple and maintainable code.
- Use type hints for public functions.
- Add docstrings for non-trivial logic.
- Use software design patterns when appropriate, but avoid overengineering.
- Use clean code principles: meaningful names, small functions, single responsibility, etc.

### Tools
- Always use MCP context7 for code generation, code analysis, update technology documentation and scripts.
- Use proxmox MCP to gather proxmox information.

## Code versioning
- Follow patterns on `CONTRIBUTING.md` for commits, branches, pull requests, issues and tags.
- Always update `CHANGELOG.md` with new features, bug fixes and breaking changes.