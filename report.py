"""Turns query results into report files: Markdown for people, JSON for programs."""

from pathlib import Path


def write_report(vulnerabilities: list[dict], reports_dir: Path) -> list[Path]:
    """Write report-<date>.md and report-<date>.json, keeping the given order, and return both paths."""
    raise NotImplementedError
