# ADR 0003: Email Monitoring (IMAP) and Delivery (SMTP)

- **Status**: Proposed
- **Date**: 2026-12-27

## Context

The system must check a configurable list of email addresses daily and report three counts for each account:

1. **Total** number of emails in the account (across folders or the configured "All Mail" folder).
2. **Inbox** message count.
3. **Unread** message count (in Inbox, or optionally across configured folders).

It also needs to send the monthly `Report_YYYY-MM.pdf` to a predetermined recipient email address.

## Decision

- **Monitoring via IMAP over SSL (port 993)** using Python's `imaplib.IMAP4_SSL` in **read-only mode** (`readonly=True` / `EXAMINE` / `STATUS`) so the monitor never alters `\Seen` flags or mutates mailboxes.
  - Per-account configuration stores: `display_name`, `email_address`, `imap_host`, `imap_port`, `username`, encrypted `password` (typically an app-specific password), `inbox_folder` (default `INBOX`), and optional `all_mail_folder` (e.g., `[Gmail]/All Mail` or `Archive` fallback that sums folders if omitted).
- **Delivery via SMTP** using `smtplib` (STARTTLS on port 587 or SSL on port 465) with credentials stored encrypted in SQLite or supplied via environment defaults for initial setup.
- **Failure isolation**: A timeout or auth failure on one email account records an error status for that account without blocking checks of other accounts or APIs.

## Consequences

- **Pros**: Works with Gmail (app password), iCloud, Fastmail, Synology MailPlus, and generic IMAP servers without vendor-specific SDKs.
- **Cons**: Providers that enforce strict OAuth2-only IMAP (disabling app passwords) will require an OAuth2 token refresh adapter in a future stage.
