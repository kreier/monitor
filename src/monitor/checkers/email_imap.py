"""Read-only IMAP email checker (Stage 2).

See ADR 0003: fetches total, inbox, and unread message counts without altering mailbox flags.
"""

from __future__ import annotations

from dataclasses import dataclass

from monitor.checkers.base import BaseChecker, CheckResult


@dataclass(frozen=True)
class ImapAccountConfig:
    """Connection settings for one monitored email account."""

    display_name: str
    email_address: str
    imap_host: str
    imap_port: int = 993
    username: str = ""
    password: str = ""
    inbox_folder: str = "INBOX"
    all_mail_folder: str | None = None


class ImapEmailChecker(BaseChecker):
    """Placeholder IMAP checker — full read-only implementation lands in Stage 2."""

    checker_type = "email_imap"

    def __init__(self, account: ImapAccountConfig) -> None:
        self.account = account

    def run(self) -> CheckResult:
        raise NotImplementedError("IMAP checking will be implemented in Stage 2.")
