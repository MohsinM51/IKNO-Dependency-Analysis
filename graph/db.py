"""Opens the Neo4j connection using the settings in .env."""

import os

from dotenv import load_dotenv
from neo4j import Driver, GraphDatabase


def connect() -> Driver:
    """Return a driver for the Neo4j database configured in .env."""
    load_dotenv()
    return GraphDatabase.driver(
        os.environ["NEO4J_URI"],
        auth=(os.environ["NEO4J_USER"], os.environ["NEO4J_PASSWORD"]),
    )
