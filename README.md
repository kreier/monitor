# monitor

Self-hosted daily monitor that checks email accounts (total, inbox, unread) and public project APIs, provides a lightweight Web UI for configuration, and emails a monthly PDF summary (`Report_YYYY-MM.pdf`) for the previous month.

## Planned Integrations

- **Email (IMAP/SMTP)**: Daily read-only counts (`total`, `inbox`, `unread`) per mailbox, plus monthly SMTP delivery of `Report_YYYY-MM.pdf`.
- **Public APIs** (extensible):
  - `kreier/solar` — PhuMy station update timestamp and energy metrics.
  - `kreier/todo` — Open task count and last updated timestamp.
  - `photo-gc.web.app` / `kreier/bilder` — Picture count, event count, database size, and last edit timestamp.

## Container Images

Published via GitHub Actions (see [ADR 0005](docs/adr/0005-containerization-and-distribution.md)):

- GitHub Container Registry: `ghcr.io/kreier/monitor`
- Docker Hub: `kreier/monitor`

Credentials and data stay on the host machine (for example, a Synology DiskStation) in a mounted `/data` volume and environment variables—never inside the image.

## Quick Start (Scaffold)

### Local Python

```bash
cp .env.example .env
python3 -m venv .venv
source .venv/bin/activate
pip install -e ".[dev,docs]"
pytest
MONITOR_DATA_DIR=./data uvicorn monitor.main:app --reload --port 8080
```

Preview the documentation site locally with `mkdocs serve` (<http://127.0.0.1:8000>).

### Docker Compose

```bash
cp .env.example .env
docker compose up --build
```

Open <http://localhost:8080> for the placeholder Web UI and <http://localhost:8080/health> for the health check.

## Documentation & Status API

- **Published Docs (GitHub Pages)**: <https://kreier.github.io/monitor/>
- **Public Build Status Endpoint**: <https://kreier.github.io/monitor/api/v1/status.json> (via [`kreier/status-api`](https://github.com/kreier/status-api))
- [Local Development & Synology DS216+II Deployment](docs/deployment-synology.md)
- [Architecture Decision Records (ADRs)](docs/adr/README.md)
- [Development Roadmap & Stages](docs/ROADMAP.md)

## Status

**Stage 0 — Foundation & Scaffold**. See [docs/ROADMAP.md](docs/ROADMAP.md) for the iterative plan.
