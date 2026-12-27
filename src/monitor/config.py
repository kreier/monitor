"""Runtime configuration loaded from environment variables.

See ADR 0002 (docs/adr/0002-storage-and-secrets-management.md).
Credentials are stored on the host machine and never baked into the image.
"""

from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class Settings:
    """Application settings sourced from environment variables."""

    data_dir: Path = Path("/data")
    timezone: str = "UTC"
    host: str = "0.0.0.0"
    port: int = 8080
    secret_key: str = ""
    daily_check_cron: str = "0 6 * * *"
    monthly_report_day: int = 1
    monthly_report_hour: int = 7

    @property
    def db_path(self) -> Path:
        return self.data_dir / "monitor.db"

    @property
    def reports_dir(self) -> Path:
        return self.data_dir / "reports"

    @property
    def logs_dir(self) -> Path:
        return self.data_dir / "logs"

    def ensure_directories(self) -> None:
        self.data_dir.mkdir(parents=True, exist_ok=True)
        self.reports_dir.mkdir(parents=True, exist_ok=True)
        self.logs_dir.mkdir(parents=True, exist_ok=True)


def load_settings() -> Settings:
    """Build Settings from the current process environment."""
    return Settings(
        data_dir=Path(os.environ.get("MONITOR_DATA_DIR", "/data")),
        timezone=os.environ.get("TZ", "UTC"),
        host=os.environ.get("MONITOR_HOST", "0.0.0.0"),
        port=int(os.environ.get("MONITOR_PORT", "8080")),
        secret_key=os.environ.get("MONITOR_SECRET_KEY", ""),
        daily_check_cron=os.environ.get("MONITOR_DAILY_CHECK_CRON", "0 6 * * *"),
        monthly_report_day=int(os.environ.get("MONITOR_MONTHLY_REPORT_DAY", "1")),
        monthly_report_hour=int(os.environ.get("MONITOR_MONTHLY_REPORT_HOUR", "7")),
    )
