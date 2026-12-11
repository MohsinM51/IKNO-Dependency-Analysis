"""Step 1: list every package in an image or folder with Syft (the SBOM)."""

from pathlib import Path


def run_syft(target: str, output_dir: Path) -> Path:
    """Run Syft on a Docker image or folder, save its JSON SBOM in output_dir, return the file path."""
    raise NotImplementedError


def parse_sbom(sbom_path: Path) -> dict:
    """Read a Syft JSON SBOM and return the asset, packages and depends_on parts of schema.json.

    Skip packages that have no purl, and name a folder asset by its absolute path.
    """
    raise NotImplementedError
