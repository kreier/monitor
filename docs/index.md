# monitor

Self-hosted daily monitor for email accounts and public project APIs, featuring a local Web UI and automated monthly PDF summary reports (`Report_YYYY-MM.pdf`).

## Architecture Overview

```mermaid
flowchart LR
    subgraph External["Monitored Targets"]
        IMAP["Email Accounts (IMAP Read-Only)"]
        APIS["Public APIs (solar, todo, bilder, status-api)"]
    end

    subgraph Container["monitor Container (Synology DS216+II)"]
        SCHED["APScheduler"]
        CHK["Checkers Registry"]
        DB[("SQLite (/data/monitor.db)")]
        PDF["ReportLab PDF (/data/reports/)"]
        WEB["FastAPI + HTMX Web UI (:8080)"]
    end

    SMTP["SMTP Recipient (Report_YYYY-MM.pdf)"]

    SCHED --> CHK
    CHK --> IMAP
    CHK --> APIS
    CHK --> DB
    WEB <--> DB
    SCHED --> PDF
    DB --> PDF
    PDF --> SMTP
```

## Key Capabilities

- **Daily Email Checks (IMAP)**: Read-only connection (`EXAMINE` / `STATUS`) recording `total`, `inbox`, and `unread` message counts per mailbox without modifying `\Seen` flags.
- **Extensible Public API Checks**: Pluggable checker registry supporting generic dotted-path JSON extraction (`http_json`, including `/api/v1/status.json` endpoints) and dedicated project adapters:
  - `kreier/solar` — PhuMy station update timestamp and energy production.
  - `kreier/todo` — Open task count and last updated timestamp.
  - `photo-gc.web.app` / `kreier/bilder` — Picture count, event count, database size, and last edit timestamp.
- **Local Web UI**: FastAPI + Jinja2/HTMX dashboard on port `8080` to configure accounts, API endpoints, schedules, and report recipients on your LAN.
- **Monthly PDF Report**: On the 1st of each month, generates `Report_YYYY-MM.pdf` for the previous month, archives it in `/data/reports/`, and emails it via SMTP.
- **Host-Only Credentials**: Passwords and tokens stay on your host machine (e.g., Synology DS216+II) encrypted at rest with `MONITOR_SECRET_KEY`—never inside Git or Docker images.

## Container Images & Public Status Endpoint

- **GitHub Container Registry**: `ghcr.io/kreier/monitor`
- **Docker Hub**: `kreier/monitor`
- **Public Build Status JSON**: [`/monitor/api/v1/status.json`](https://kreier.github.io/monitor/api/v1/status.json) (generated automatically on deploy via [`kreier/status-api`](https://github.com/kreier/status-api))

## Next Steps

- Follow the [Local Dev & Synology DS216+II Guide](deployment-synology.md) to run and test locally before deploying containers.
- Track iterative implementation progress in the [Development Roadmap](ROADMAP.md).
- Review design rationale in the [Architecture Decision Records](adr/README.md).
