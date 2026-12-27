"""Base checker contract and normalized result type (ADR 0004)."""

from __future__ import annotations

from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


@dataclass(frozen=True)
class CheckResult:
    """Normalized outcome of a single email or API check."""

    source_type: str  # "email" | "api"
    source_name: str
    checker_type: str
    status: str  # "ok" | "error"
    metrics: dict[str, Any] = field(default_factory=dict)
    error_message: str | None = None
    checked_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


class BaseChecker(ABC):
    """Interface implemented by all email and API checkers."""

    checker_type: str = "base"

    @abstractmethod
    def run(self) -> CheckResult:
        """Execute the check and return a normalized CheckResult."""
