# IKNO Dependency Analysis

When a critical vulnerability drops, which of our systems are exposed? IKNO scans Docker images and folders, keeps an inventory of every package in a Neo4j graph, and answers that question with one command.

## How it works

```
image or folder → Syft (SBOM) → Grype (vulnerabilities) → Neo4j graph → answers
```

1. **Syft** lists every package in the target.
2. **Grype** matches those packages against known vulnerabilities, with severity, EPSS, the CISA KEV flag, fix versions and a risk score.
3. **The loader** writes the result into Neo4j: assets contain packages, vulnerabilities affect packages.
4. **The queries** follow those links across every system scanned so far.

## Commands

| Command | Question it answers |
| --- | --- |
| `python cli.py scan <image-or-folder>` | Add this system to the inventory. A re-scan replaces the old snapshot. |
| `python cli.py find <package>` | Which systems run this package at all? |
| `python cli.py exposure <vuln-id>` | Which systems does this vulnerability reach, and what's the fix? |
| `python cli.py top [--limit N]` | What should we fix first? |
| `python cli.py report` | Write the full report to `reports/` as Markdown and JSON. |

The lab targets are `php:7.4-apache`, `vulnerables/web-dvwa`, `bkimminich/juice-shop` and this repo's own folder. To explore the graph visually, open the Neo4j Browser at http://localhost:7474.

## Setup

You need Python 3.12, Docker Desktop and these exact tool versions:

| Tool | Version |
| --- | --- |
| Syft | 1.57.2 |
| Grype | 0.122.1 |

On Windows, install WSL2 (Ubuntu) and run everything inside it.

```bash
# Syft and Grype, pinned (installs to ~/.local/bin, which must be on your PATH)
curl -sSfL https://raw.githubusercontent.com/anchore/syft/main/install.sh | sh -s -- -b ~/.local/bin v1.57.2
curl -sSfL https://raw.githubusercontent.com/anchore/grype/main/install.sh | sh -s -- -b ~/.local/bin v0.122.1
grype db update

# Python libraries, inside a venv
python3.12 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

# Local settings, then start Neo4j
cp .env.example .env     # set your own password in .env
docker compose up -d     # Neo4j needs about 30 seconds to start

# Every line should say OK
bash scripts/check_setup.sh
```

## Project layout

```
├── cli.py                 the commands you type
├── sbom.py                runs Syft: packages and dependency links
├── vulns.py               runs Grype: vulnerabilities and what they affect
├── graph/
│   ├── db.py              opens the Neo4j connection from .env
│   ├── loader.py          writes one scan result into the graph
│   └── queries.py         find, exposure, top
├── report.py              query results to reports/*.md and *.json
├── schema.json            the scan result contract between scanner and graph
├── docker-compose.yml     runs Neo4j
├── scripts/check_setup.sh is this laptop ready?
├── requirements.txt       pinned Python libraries
└── .env.example           template for your local .env
```

## Roadmap

MVP target: 24 December 2026.

- [ ] `sbom.py` and `vulns.py`: turn an image into one scan result
- [ ] `graph/loader.py` and `graph/queries.py`: load it and answer find, exposure and top
- [ ] `report.py`: Markdown and JSON reports
- [ ] After the MVP: CI/CD, network scanning with Nmap, OSV, fix plans and what-if simulations, a dashboard

## Contributors

Built by two collaborators: one on the scanner side, one on the graph side.

## License

MIT
