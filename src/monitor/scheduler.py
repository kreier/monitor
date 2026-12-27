"""In-process APScheduler wiring (Stage 3)."""

from __future__ import annotations

from monitor.config import Settings


def start_scheduler(settings: Settings) -> None:
    """Placeholder scheduler entry point — APScheduler jobs land in Stage 3."""
    _ = settings
