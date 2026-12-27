"""SMTP report delivery (ADR 0003 & ADR 0006, Stage 5)."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class SmtpConfig:
    """SMTP connection settings for sending monthly PDF reports."""

    host: str
    port: int = 587
    username: str = ""
    password: str = ""
    sender: str = ""
    use_starttls: bool = True
    use_ssl: bool = False


def send_report_email(config: SmtpConfig, recipient: str, period: str, pdf_path: Path) -> None:
    """Placeholder SMTP sender — full MIME attachment dispatch lands in Stage 5."""
    raise NotImplementedError("SMTP report delivery will be implemented in Stage 5.")
