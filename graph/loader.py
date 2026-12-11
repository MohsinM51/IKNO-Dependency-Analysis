"""Writes one scan result into the graph. schema.json defines its shape."""

from neo4j import Driver


def load_scan(driver: Driver, scan: dict) -> None:
    """Merge one scan result into the graph, replacing that asset's previous snapshot.

    Delete the asset's old CONTAINS edges first, then MERGE (never CREATE) every
    node and edge, so loading the same scan twice changes nothing.
    """
    raise NotImplementedError
