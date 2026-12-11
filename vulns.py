"""Step 2: match the SBOM's packages against known vulnerabilities with Grype."""

from pathlib import Path


def run_grype(sbom_path: Path, output_dir: Path) -> Path:
    """Run Grype on a saved SBOM, save its JSON report in output_dir, return the file path."""
    raise NotImplementedError


def parse_report(report_path: Path) -> dict:
    """Read a Grype JSON report and return the vulnerabilities and affects parts of schema.json."""
    raise NotImplementedError
