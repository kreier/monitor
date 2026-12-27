# ADR 0006: Monthly PDF Report Generation and Dispatch

- **Status**: Proposed
- **Date**: 2026-12-27

## Context

At the beginning of each month, `monitor` must generate a PDF summary for the **previous** calendar month named `Report_YYYY-MM.pdf` and email it to a predetermined recipient address.

## Decision

1. **Scheduling**:
   - Run the monthly report job on the 1st of every month (configurable day and time in the configured `TZ`, e.g., `07:00` on day `1`).
   - Compute the reporting window strictly for the previous month (`YYYY-MM`, from the 1st at `00:00:00` to the last day at `23:59:59` in the configured timezone).
2. **Content & file naming**:
   - Save the file to `/data/reports/Report_YYYY-MM.pdf`.
   - Include:
     - Executive summary (period, total checks run, error count).
     - Email accounts table (start/end/min/max/delta for total, inbox, and unread counts).
     - API monitors section (latest values, deltas such as energy produced or picture/event growth, last updated timestamps).
     - Notable errors or missed check days.
3. **Delivery & idempotency**:
   - Record every report run in a `report_runs` table (`period`, `file_path`, `recipient`, `status`, `sent_at`, `error_message`).
   - Skip automatic duplicate sending if a `sent` record already exists for that `period` (manual re-send remains available from the Web UI).

## Consequences

- **Pros**: Predictable filename, full audit trail of sent reports, archived PDFs accessible on the host disk, safe against container restarts on the 1st of the month.
- **Cons**: If the container is offline during the scheduled window, a catch-up check on startup should be added in Stage 5 so missed monthly reports are still generated once.
