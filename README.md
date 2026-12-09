# ikno

A vulnerability blast-radius analyzer. Give it a starting point, such as a vulnerable dependency, a compromised host, or a leaked credential, and it maps everything reachable from there: which services depend on the affected package, which hosts can talk to which, and what sits in between. The output is a ranked "blast radius" graph that answers one question: if this one thing gets hit, what else falls?

## Features

- Builds a full dependency tree from a codebase or lockfile (SBOM via Syft)
- Matches every dependency against live CVE data (Grype and the OSV.dev API)
- Scans the lab network for hosts, open ports and services (Nmap)
- Joins dependencies and network topology in one Neo4j graph
- Shortest-path Cypher queries trace how a compromise cascades to everything downstream
- Ranks CVEs by exploit probability (EPSS scores) so the worst exposure surfaces first
- Outputs a markdown/JSON report of the findings

## Architecture

Two pipelines feed one graph:

```
                        +------------------+
  repo / lockfile --> Syft (SBOM) --> Grype / OSV API
                                            |
                                            v
                                       +---------+      shortest-path
                                       |  Neo4j  | -->  blast-radius
                                       |  graph  |      queries + report
                                       +---------+
                                            ^
  lab network --> Nmap scan --> python-nmap +
  (hosts, ports, services)    (parsed JSON)
```

- **Dependency pipeline:** Syft generates an SBOM, then Grype and the OSV API match each package to known CVEs.
- **Network pipeline:** Nmap scans the lab environment; the parsed results become host and connection nodes.
- **Graph:** both pipelines write to Neo4j through one shared JSON schema for nodes and edges, so a package CVE and a network path can be traversed in the same query.

## Tech stack

| Piece | Tool |
| --- | --- |
| Language | Python 3.12 |
| SBOM generation | Syft |
| CVE matching | Grype, OSV.dev API |
| Network scanning | Nmap (via python-nmap) |
| Graph database | Neo4j Community (Docker) |
| Blast-radius queries | Cypher shortest paths |
| Exploit ranking | EPSS API |
| Environment | Docker Compose |

## Getting started

### Prerequisites

- Docker and Docker Compose
- Syft (`brew install syft`, or see the Syft docs)
- Grype (`brew install grype`)
- Nmap

### Setup

```bash
git clone https://github.com/<your-username>/ikno.git
cd ikno
docker compose up -d        # starts Neo4j
pip install -r requirements.txt
```

## Usage

Point it at the sample lab (a demo repo plus a few services in Docker Compose):

```bash
# 1. Scan dependencies and match CVEs
python -m ikno deps --target ./sample-repo

# 2. Scan the lab network
python -m ikno net --target 172.18.0.0/24

# 3. Ask the graph: what falls if this node is compromised?
python -m ikno blast --from "pkg:openssl@1.1.1"
```

The report lists every node reachable from the starting point, ranked by EPSS score.

## Project structure

```
ikno/
├── deps/       # Syft + Grype/OSV pipeline
├── net/        # Nmap scanning and parsing
├── graph/      # Neo4j loader and Cypher queries
├── schema/     # shared JSON schema for nodes and edges
├── lab/        # Docker Compose sample environment
└── report/     # markdown/JSON report generation
```

## Roadmap

- [ ] Dependency pipeline: SBOM to CVE list
- [ ] Network pipeline: Nmap to parsed topology
- [ ] Shared node/edge schema
- [ ] Neo4j loader and shortest-path queries
- [ ] EPSS-based ranking
- [ ] FastAPI dashboard for the graph

## Contributors

Built by two collaborators: one on the dependency/CVE pipeline, one on the network and graph side.

## License

MIT
