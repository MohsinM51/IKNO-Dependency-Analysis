"""Turns query results into report files: Markdown for people, JSON for programs."""

from pathlib import Path


def write_report(vulnerabilities: list[dict], reports_dir: Path) -> list[Path]:
    """Write report-<date>.md and report-<date>.json in fix-first order, return both paths."""
    raise NotImplementedError
