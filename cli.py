"""The commands you type. Run them with the venv active:

    python cli.py scan php:7.4-apache
    python cli.py find php
    python cli.py exposure CVE-2024-4577
    python cli.py top --limit 5
    python cli.py report
"""

import argparse
from pathlib import Path

from neo4j import Driver

import report
import sbom
import vulns
from graph import loader, queries
from graph.db import connect

ROOT = Path(__file__).resolve().parent
OUTPUT_DIR = ROOT / "output"
REPORTS_DIR = ROOT / "reports"


def run_scan(driver: Driver, args: argparse.Namespace) -> None:
    sbom_path = sbom.run_syft(args.target, OUTPUT_DIR)
    grype_path = vulns.run_grype(sbom_path, OUTPUT_DIR)
    scan = sbom.parse_sbom(sbom_path) | vulns.parse_grype(grype_path)  # one scan result, as in schema.json
    loader.load_scan(driver, scan)
    print(f"{args.target}: {len(scan['packages'])} packages, {len(scan['vulnerabilities'])} vulnerabilities")


def run_find(driver: Driver, args: argparse.Namespace) -> None:
    print_table(queries.assets_with_package(driver, args.package))


def run_exposure(driver: Driver, args: argparse.Namespace) -> None:
    print_table(queries.assets_exposed_to(driver, args.vuln_id))


def run_top(driver: Driver, args: argparse.Namespace) -> None:
    print_table(queries.top_vulnerabilities(driver, args.limit))


def run_report(driver: Driver, args: argparse.Namespace) -> None:
    for path in report.write_report(queries.top_vulnerabilities(driver, limit=None), REPORTS_DIR):
        print(f"Wrote {path}")


def print_table(rows: list[dict]) -> None:
    """Print rows as aligned columns, with the dict keys as the header."""
    if not rows:
        print("No results.")
        return
    headers = list(rows[0])
    table = [headers]
    for row in rows:
        table.append(["-" if row[header] is None else str(row[header]) for header in headers])
    widths = [max(len(cell) for cell in column) for column in zip(*table)]
    for cells in table:
        print("  ".join(cell.ljust(width) for cell, width in zip(cells, widths)).rstrip())


def positive_int(text: str) -> int:
    """argparse type for --limit: a whole number of 1 or more."""
    value = int(text)
    if value < 1:
        raise argparse.ArgumentTypeError("must be 1 or more")
    return value


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Find which of your systems a vulnerability reaches.")
    commands = parser.add_subparsers(required=True, metavar="command")

    command = commands.add_parser("scan", help="add a system (Docker image or folder) to the inventory")
    command.add_argument("target", help="Docker image (e.g. php:7.4-apache) or folder path")
    command.set_defaults(handler=run_scan)

    command = commands.add_parser("find", help="list every system that contains a package")
    command.add_argument("package", help="package name, or part of one (e.g. php)")
    command.set_defaults(handler=run_find)

    command = commands.add_parser("exposure", help="show every system a vulnerability reaches")
    command.add_argument("vuln_id", metavar="vuln-id", help="e.g. CVE-2024-4577")
    command.set_defaults(handler=run_exposure)

    command = commands.add_parser("top", help="the riskiest vulnerabilities, known-exploited first")
    command.add_argument("--limit", type=positive_int, default=10, help="how many to show (default: 10)")
    command.set_defaults(handler=run_top)

    command = commands.add_parser("report", help="write the full report to reports/")
    command.set_defaults(handler=run_report)

    return parser


def main() -> None:
    args = build_parser().parse_args()
    with connect() as driver:
        args.handler(driver, args)


if __name__ == "__main__":
    main()
