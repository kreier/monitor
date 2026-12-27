"""Smoke tests for the Stage 0 scaffold.

Uses only the Python standard library so it can run before installing optional deps.
"""

from __future__ import annotations

import sqlite3
import sys
import tempfile
import unittest
from datetime import date
from pathlib import Path

SRC_DIR = Path(__file__).resolve().parents[1] / "src"
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from monitor.checkers.http_api import extract_dotted_path
from monitor.config import Settings
from monitor.db.schema import init_db
from monitor.reports.pdf import previous_month_period, report_filename


class ScaffoldTests(unittest.TestCase):
    def test_previous_month_period(self) -> None:
        self.assertEqual(previous_month_period(date(2026, 1, 1)), "2025-12")
        self.assertEqual(previous_month_period(date(2026, 12, 15)), "2026-11")
        self.assertEqual(previous_month_period(date(2026, 3, 2)), "2026-02")

    def test_report_filename(self) -> None:
        self.assertEqual(report_filename("2025-12"), "Report_2025-12.pdf")

    def test_extract_dotted_path(self) -> None:
        payload = {
            "station": {"phumy": {"energy_kwh": 42.5, "updated_at": "2026-12-27T06:00:00Z"}},
            "items": [{"id": 1}, {"id": 2}],
        }
        self.assertEqual(extract_dotted_path(payload, "station.phumy.energy_kwh"), 42.5)
        self.assertEqual(extract_dotted_path(payload, "items.1.id"), 2)
        self.assertIsNone(extract_dotted_path(payload, "station.missing.key"))

    def test_init_db_creates_expected_tables(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            settings = Settings(data_dir=Path(tmp))
            settings.ensure_directories()
            init_db(settings.db_path)

            with sqlite3.connect(settings.db_path) as conn:
                tables = {
                    row[0]
                    for row in conn.execute(
                        "SELECT name FROM sqlite_master WHERE type='table'"
                    ).fetchall()
                }
            self.assertTrue(
                {"email_accounts", "api_targets", "check_results", "report_runs", "settings"}.issubset(
                    tables
                )
            )

    def test_mkdocs_nav_targets_exist(self) -> None:
        repo_root = Path(__file__).resolve().parents[1]
        mkdocs_yml = (repo_root / "mkdocs.yml").read_text(encoding="utf-8")
        docs_dir = repo_root / "docs"
        referenced_md: list[str] = []
        in_nav = False
        for line in mkdocs_yml.splitlines():
            if line.startswith("nav:"):
                in_nav = True
                continue
            if in_nav and line and not line.startswith(" "):
                break
            if in_nav and ".md" in line:
                md_path = line.split(":")[-1].strip() if ":" in line else line.lstrip("- ").strip()
                if md_path.endswith(".md"):
                    referenced_md.append(md_path)

        self.assertGreaterEqual(len(referenced_md), 10)
        for rel in referenced_md:
            self.assertTrue((docs_dir / rel).is_file(), f"Missing docs page referenced in nav: {rel}")


if __name__ == "__main__":
    unittest.main()
