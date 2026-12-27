# ADR 0002: Host-Mounted Storage and Secrets Management

- **Status**: Proposed
- **Date**: 2026-12-27

## Context

The container connects to personal email accounts and sends email via SMTP. Credentials must **never** be committed to Git, baked into Docker images, or hard-coded. On a Synology DiskStation (Container Manager), users expect persistent state and secrets to live on the host filesystem (for example under `/volume1/docker/monitor/data`).

## Decision

1. **Single persistent mount point**: Mount one host directory to `/data` inside the container:
   - `/data/monitor.db` — SQLite database holding targets, settings, check history, and report logs.
   - `/data/reports/` — Archived monthly reports (`Report_YYYY-MM.pdf`).
   - `/data/logs/` — Optional rotating application logs (in addition to stdout/stderr).
2. **Environment-based master key**:
   - Provide `MONITOR_SECRET_KEY` (a Fernet symmetric key) via `.env` on the host machine or container environment variables.
   - Encrypt sensitive fields stored in SQLite (IMAP passwords/app passwords, SMTP password, optional API tokens) using `cryptography.fernet.Fernet` with `MONITOR_SECRET_KEY`.
3. **Bootstrap & backup**:
   - Ship `.env.example` documenting all required variables with dummy values.
   - Keep `.env` and `data/` excluded via `.gitignore`.
   - Backups are simply copying the host `/data` directory **and** storing `MONITOR_SECRET_KEY` safely outside the repository.

## Consequences

- **Pros**: Clean separation between stateless image and stateful host data; credentials stay on the Synology host and are encrypted at rest in SQLite.
- **Cons**: Losing `MONITOR_SECRET_KEY` means saved passwords must be re-entered in the Web UI (historical metrics remain readable).
