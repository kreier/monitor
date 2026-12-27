# Development Roadmap

This project is structured in iterative stages so every stage produces a working, testable increment.

## Stage 0 — Foundation & Scaffold (Current)

- **Goal**: Establish repository layout, ADRs, configuration templates, Docker/Compose skeleton, CI publish workflow, and smoke tests.
- **Deliverables**:
  - `docs/adr/0001` through `0006`
  - `src/monitor/` package skeleton with FastAPI app and `/health` endpoint
  - `Dockerfile`, `compose.yaml`, `.env.example`, `.github/workflows/docker-publish.yml`
  - `tests/test_scaffold.py`
- **Exit Criteria**: Scaffold imports cleanly, smoke tests pass, and Docker build succeeds locally.

## Stage 1 — Storage, Secrets & Public API Checkers

- **Goal**: Persist configuration and check results in SQLite; query public APIs via a pluggable checker interface.
- **Deliverables**:
  - SQLite initialization and repository helpers (`src/monitor/db/`)
  - Fernet encryption/decryption wrapper using `MONITOR_SECRET_KEY`
  - Generic `http_json` checker (`src/monitor/checkers/http_api.py`)
  - Dedicated adapters (added as endpoints are finalized):
    - `kreier/solar` (PhuMy station update & energy)
    - `kreier/todo` (open tasks & last updated)
    - `photo-gc.web.app` / `kreier/bilder` (pictures, events, DB size, last edit)
- **Testing**: Unit tests with mocked HTTP responses (`httpx.MockTransport` / fixtures); manual CLI/API run against live public URLs.

## Stage 2 — Daily Email Checking (IMAP)

- **Goal**: Read-only IMAP check returning total messages, inbox count, and unread count per configured account.
- **Deliverables**:
  - IMAP connector (`src/monitor/checkers/email_imap.py`) using `EXAMINE` / `STATUS` in read-only mode
  - Configurable `all_mail_folder` (e.g., `[Gmail]/All Mail`) with fallback to summing folders
  - Per-account error isolation and connection timeout handling
- **Testing**: Unit tests with fake IMAP server responses; live integration test against one test account using an app password from `.env`.

## Stage 3 — Scheduler & History

- **Goal**: Automate daily checks and persist time-series snapshots.
- **Deliverables**:
  - APScheduler integration (`src/monitor/scheduler.py`) respecting `TZ`
  - Daily check job executing all enabled email and API checkers
  - Failure logging and retry policy
  - Manual "Run all checks now" endpoint
- **Testing**: Unit tests for schedule trigger wiring and previous-period date math; verify snapshots persist across app restarts.

## Stage 4 — Web UI Management

- **Goal**: Provide a clean, lightweight Web UI for day-to-day configuration and inspection.
- **Deliverables**:
  - Dashboard (`/`): latest status for every email account & API target, recent errors, next scheduled run
  - Management pages (Jinja2 + HTMX):
    - Email accounts CRUD + "Test connection" button
    - API targets CRUD + "Test endpoint" button
    - Schedule, timezone, SMTP, and report recipient settings
    - History view and manual report archive download list
  - Optional basic auth or session password for securing the UI on a LAN
- **Testing**: FastAPI `TestClient` tests for routes and form validation; browser walkthrough of adding, editing, testing, and deleting a target.

## Stage 5 — Monthly PDF Report & Email Dispatch

- **Goal**: Generate `Report_YYYY-MM.pdf` for the previous month and send it via email on the 1st of each month.
- **Deliverables**:
  - Previous-month aggregation queries (start/end/min/max/delta)
  - ReportLab PDF generator (`src/monitor/reports/pdf.py`) saving to `/data/reports/Report_YYYY-MM.pdf`
  - SMTP mailer (`src/monitor/reports/mailer.py`) with PDF attachment
  - `report_runs` idempotency table + startup catch-up check if the 1st was missed
  - Web UI button to generate/preview/send a test report for any selected month
- **Testing**: Verify PDF creation and non-empty layout with fixture data; verify SMTP dispatch against a local SMTP sink (e.g., Mailpit) and then a real recipient.

## Stage 6 — Container Hardening & Synology Deployment

- **Goal**: Ship reliable multi-arch images to GHCR and Docker Hub and run continuously on a Synology DiskStation.
- **Deliverables**:
  - Verify `linux/amd64` and `linux/arm64` builds via GitHub Actions
  - Confirm pulls from `ghcr.io/kreier/monitor` and `kreier/monitor`
  - Configure `DOCKERHUB_USERNAME` and `DOCKERHUB_TOKEN` secrets
  - Synology Container Manager setup guide (bind mount `/volume1/docker/monitor/data`, env vars, backup instructions)
- **Testing**: Run the published image via `compose.yaml` on the target host, verify `/health`, persistent `/data`, daily schedule, and monthly report delivery.
