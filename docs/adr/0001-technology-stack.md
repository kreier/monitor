# ADR 0001: Technology Stack

- **Status**: Proposed
- **Date**: 2026-12-27

## Context

`monitor` is a self-hosted service intended to run continuously inside a single Docker container on low-power hardware such as a Synology DiskStation. It must:

1. Check multiple email accounts daily (IMAP).
2. Poll an extensible list of public HTTP APIs daily.
3. Serve a lightweight Web UI for managing accounts, API targets, schedules, and report settings.
4. Generate a monthly PDF report (`Report_YYYY-MM.pdf`) and email it (SMTP).
5. Stay simple to maintain, test, and iterate on by a single developer.

## Decision

Use a single-process **Python 3.12+** stack with zero frontend build step:

- **Web framework**: FastAPI + Uvicorn (async-ready, typed, built-in OpenAPI docs).
- **Web UI**: Jinja2 server-rendered templates enhanced with HTMX for interactive updates (no Node.js/npm toolchain needed).
- **Database**: SQLite (WAL mode) stored on a host-mounted volume.
- **Scheduler**: APScheduler (in-process, timezone-aware cron triggers).
- **HTTP client**: `httpx` for public API checks.
- **Email**: Standard library `imaplib` (read-only mailbox counts) and `smtplib` + `email.message` (monthly report delivery).
- **PDF generation**: ReportLab (pure Python, small container footprint, no headless browser or Cairo/Pango system dependencies).
- **Testing**: `pytest` + `pytest-asyncio` (or standard unittest/pytest fixtures).

## Consequences

- **Pros**: Small Docker image, low RAM usage on Synology NAS, fast local setup, single language across backend, UI templates, scheduler, and PDFs.
- **Cons**: ReportLab layouts are more verbose than HTML-to-PDF (e.g., WeasyPrint). If richer report styling becomes essential later, this decision can be superseded by WeasyPrint once its native dependencies are acceptable.
