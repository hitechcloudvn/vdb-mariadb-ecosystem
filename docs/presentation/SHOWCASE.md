<p align="center"><img src="images/banner-en.png" alt="vDB MariaDB ecosystem"></p>

# vDB MariaDB ecosystem: showcase

**English** · [Tiếng Việt](SHOWCASE.vi.md) · [Back to README](../../README.md)

Index of the open source tools, examples and lessons around HiTechCloud vDB MariaDB.

Download: [PowerPoint](vdb-mariadb-ecosystem-en.pptx) · [PDF](vdb-mariadb-ecosystem-en.pdf)

## Find the repository you need

| Before | With this project |
| --- | --- |
| Projects are spread over many repositories | One table per topic with a short description and CI status |
| A README list goes stale | The tables are generated from catalog.json and checked in CI |
| Unclear what is official MariaDB and what is not | Brand rules and a disclaimer apply to every listed repository |

## What the index covers

<img src="images/features-en.png" alt="Agents and MCP; MariaDB Vector; Operations; Application examples; Workshop; Community tools">

## How the index stays correct

<img src="images/flow-en.png" alt="catalog.json → catalog.py → CI check → Remote check">

## Files in this repository

| Part | What it does |
| --- | --- |
| catalog.json | Repository names, topics and descriptions |
| scripts/catalog.py | Renders the tables, checks them and checks GitHub |
| ecosystem.md | HiTechCloud profile for the MariaDB Ecosystem Hub |
| docs/brand-and-licensing.md | Trademark and licence rules for all repositories |

## Three ways to begin

1. Building an app: open vdb-mariadb-snippets or the example for your framework
2. Running a service: see Terraform, migrate, backup and observability
3. Using agents: begin with vdb-mariadb-mcp and vdb-mariadb-agent-plugins

```bash
# edit catalog.json, then render both READMEs
python scripts/catalog.py

# what CI runs
python scripts/catalog.py --check
python scripts/catalog.py --verify-remote
pytest -q
```

## What this index is not

- **No prices here.** Prices are on the vDB MariaDB product page only
- **Ecosystem Hub listing in progress.** HiTechCloud's listing on the MariaDB Ecosystem Hub is not confirmed yet
- **Do not edit the tables by hand.** Change catalog.json and run scripts/catalog.py

## Deck preview

[<img src="images/deck-en.png" alt="Deck preview">](vdb-mariadb-ecosystem-en.pdf)
