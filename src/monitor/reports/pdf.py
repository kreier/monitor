"""Monthly PDF report builder (ADR 0006, Stage 5).

Produces Report_YYYY-MM.pdf for the previous calendar month.
"""

from __future__ import annotations

from datetime import date
from pathlib import Path


def previous_month_period(today: date | None = None) -> str:
    """Return the previous calendar month formatted as 'YYYY-MM'."""
    ref = today or date.today()
    if ref.month == 1:
        return f"{ref.year - 1:04d}-12"
    return f"{ref.year:04d}-{ref.month - 1:02d}"


def report_filename(period: str) -> str:
    """Return the canonical monthly report filename for a 'YYYY-MM' period."""
    return f"Report_{period}.pdf"


def generate_monthly_pdf(period: str, output_dir: Path) -> Path:
    """Placeholder PDF generator — ReportLab layout lands in Stage 5."""
    raise NotImplementedError(
        f"PDF generation for {report_filename(period)} will be implemented in Stage 5."
    )
