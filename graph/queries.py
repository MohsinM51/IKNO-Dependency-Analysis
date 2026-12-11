"""The questions we ask the graph. Each returns a list of dicts and prints nothing."""

from neo4j import Driver


def assets_with_package(driver: Driver, name: str) -> list[dict]:
    """Return every asset holding a package whose name contains `name`, ignoring case."""
    raise NotImplementedError


def assets_exposed_to(driver: Driver, vuln_id: str) -> list[dict]:
    """Return each asset a vulnerability reaches, with the affected package and its fix."""
    raise NotImplementedError


def top_vulnerabilities(driver: Driver, limit: int | None) -> list[dict]:
    """Return the riskiest vulnerabilities, known-exploited first, with the names of the assets each reaches.

    Pass limit=None to get all of them.
    """
    raise NotImplementedError
