"""Opens the Neo4j connection using the settings in .env."""

import os

from dotenv import load_dotenv
from neo4j import Driver, GraphDatabase


def connect() -> Driver:
    """Return a driver that has already reached Neo4j, so a stopped container or wrong password fails here."""
    load_dotenv()
    driver = GraphDatabase.driver(
        os.environ["NEO4J_URI"],
        auth=(os.environ["NEO4J_USER"], os.environ["NEO4J_PASSWORD"]),
    )
    driver.verify_connectivity()
    return driver
