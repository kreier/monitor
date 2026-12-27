"""Generic HTTP JSON API checker and registry (Stage 1).

See ADR 0004: supports dotted-path extraction now and dedicated adapters
(e.g., kreier/solar, kreier/todo, photo-gc.web.app / kreier/bilder) later.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from monitor.checkers.base import BaseChecker, CheckResult


def extract_dotted_path(payload: Any, path: str) -> Any:
    """Walk nested dicts/lists using dotted notation (e.g., 'station.phumy.energy_kwh')."""
    current = payload
    for part in path.split("."):
        if isinstance(current, dict) and part in current:
            current = current[part]
        elif isinstance(current, list) and part.isdigit():
            idx = int(part)
            if 0 <= idx < len(current):
                current = current[idx]
            else:
                return None
        else:
            return None
    return current


@dataclass(frozen=True)
class HttpApiTarget:
    """Configuration for a public HTTP JSON API target."""

    name: str
    url: str
    field_map: dict[str, str] = field(default_factory=dict)
    timeout_seconds: float = 15.0


class HttpJsonChecker(BaseChecker):
    """Placeholder HTTP JSON checker — live httpx execution lands in Stage 1."""

    checker_type = "http_json"

    def __init__(self, target: HttpApiTarget) -> None:
        self.target = target

    def run(self) -> CheckResult:
        raise NotImplementedError("HTTP JSON checking will be implemented in Stage 1.")


CHECKER_REGISTRY: dict[str, type[BaseChecker]] = {
    HttpJsonChecker.checker_type: HttpJsonChecker,
}
