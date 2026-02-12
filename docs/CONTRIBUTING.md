# Contributing Guide

Thanks for contributing to **News Chat Deliver**. This project is a Python-based pipeline that collects news, sends items for approval via chat, and publishes approved content.

## 1) Development Scope

Please keep changes aligned with the current architecture:

`Scheduler -> Scraper -> Normalizer -> Deduplicator -> Bot -> Publisher -> SQLite`

Core rules:

- Keep scraping lightweight (respect delays and rate limits).
- Keep deduplication based on `hash(title + url)`.
- Keep approval flow menu/callback oriented.
- Keep persistence in SQLite (`users`, `topics`, `channels`, `news`, `approvals`, `logs`).


## 3) Python Standards

- Target Python 3.11+ (recommended).
- Use type hints for public functions.
- Keep functions small and focused.
- Use clear naming in English.
- Add docstrings for non-trivial logic.
- Prefer standard library and simple solutions.

Suggested tools:

- `black` (format)
- `ruff` (lint)
- `pytest` (tests)

## 4) Testing

- Add/adjust tests for all behavior changes.
- Cover critical paths:
  - scraping parsing
  - normalization
  - deduplication
  - approval/publish flow
  - DB writes/logging

Run:

```bash
pytest -q
```

## 5) Security and Reliability

- Never hardcode tokens/passwords.
- Use environment variables for sensitive data.
- Validate external input (URLs, callbacks, payloads).
- Log errors with enough context (without leaking secrets).
- Keep retry/backoff conservative to avoid scraping abuse.

## 6) Git Workflow

### Branch naming

- `feat/<short-description>`
- `fix/<short-description>`
- `chore/<short-description>`
- `docs/<short-description>`
- `test/<short-description>`

### Commit convention (Conventional Commits)

- `feat: ...`
- `fix: ...`
- `docs: ...`
- `refactor: ...`
- `test: ...`
- `chore: ...`

Examples:

- `feat: add topic frequency field to scheduler`
- `fix: prevent duplicate news by normalized url`

### Pull Requests

PRs should include:

- Objective and scope
- Linked issue (if any)
- Test evidence (`pytest` output or equivalent)
- Notes about DB/schema impact
- Screenshots/log snippets for bot flow changes (when useful)

## 7) Issues

When opening an issue, include:

- Expected behavior
- Current behavior
- Steps to reproduce
- Environment details (OS, Python version, container/local)
- Relevant logs

## 8) Versioning and Tags

Use semantic versioning:

- `vMAJOR.MINOR.PATCH`

Examples:

- `v0.1.0` for new features
- `v0.1.1` for bugfix-only release

## 9) Documentation

- Keep technical documentation in English.
- Update `README.md` and `docs/plan.md` when architecture/flow changes.
- Keep this guide updated when workflow conventions change.
