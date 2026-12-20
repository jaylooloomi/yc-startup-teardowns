# YC Startup Teardowns

**Out of startup ideas? Give your agent a YC company to take apart, then turn one of its choices into an idea you can test.**

[English](README.md) · [繁體中文](README.zh-TW.md)

[![Agent Skills](https://img.shields.io/badge/Agent-Skills-5542c6)](skills/product-teardown/SKILL.md) [![JSON catalog](https://img.shields.io/badge/Catalog-JSON-177a5f)](data/catalog/index.json) [![2027 Winter](https://img.shields.io/badge/2027-Winter-e86525)](data/catalog/W27.json) [![2026 cohorts](https://img.shields.io/badge/Cohorts-2026-3b6ac5)](#2026)

[P41–P43 · CLI / MCP](docs/agent-workflows.md) · `python tools/yc.py startup "台灣小型旅館" --full --top 3`

<!-- agent-stats --> catalog 6417 · reviewed 9 · taiwan 68 · coverage 3189 · sample 680 · demand 101 · topics 100 · teardowns 17 · W27 union 34

[Agent guide](llms.txt) · [Idea studio](docs/index.html) — download this single HTML file and open it locally.

![Startup evidence cards break into product features and become an experiment](docs/images/yc-teardowns-hero.png)

[Company classification schema and data](docs/company-classification.md) · [Research tools and dashboard](docs/research.md) · [SaaS opportunity scoring](docs/opportunities.md)

## Start here: agent quickstart

Read [AGENTS.md](AGENTS.md) and the [product teardown skill](skills/product-teardown/SKILL.md). The lookup commands return JSON and run locally without fetching YC pages.

```sh
python tools/find_source.py --list-batches
python tools/find_source.py --batch W27 --catalog
python tools/find_source.py plyxl --batch W27
python tools/find_source.py --batch F26 --catalog
```

Use the returned official YC links for the original evidence. Separate what the sources say, what you infer, and how to test it. Never assume a catalog entry has been individually checked or that a proposed experiment has passed.

### 2027

[Winter 2027 catalog](data/catalog/W27.json) has 30 companies in the December 14, 2026 snapshot. The [reviewed source manifest](sources/yc/W27/manifest.json) is a separate set of individually checked companies. Start with [Plyxl](batches/W27/plyxl.md), [Operon](batches/W27/operon.md), or [AgentWeb](batches/W27/agentweb.md).

### 2026

854 companies in the same snapshot: [Fall](data/catalog/F26.json) · [Summer](data/catalog/S26.json) · [Spring](data/catalog/SP26.json) · [Winter](data/catalog/W26.json). The full historical catalog has 6,417 distinct records (2005–2027). These are snapshot counts, not a claim of live directory completeness.

## Repository map

| Path | Use it for |
| --- | --- |
| `data/catalog/` | Machine-readable company and cohort index with source URLs. |
| `sources/yc/` | Individually checked official source links, with provenance. |
| `batches/`, `data/index.json` | Original teardowns and their index. |
| `reports/` | Cohort trend reports with stated denominators, e.g. [W27 agent infrastructure](reports/W27-agent-infra.md). |
| `skills/` | Reusable analysis: product wedge, features, strengths, patterns, and feasibility. |
| `experiments/` | Testable hypotheses and evidence; proposals are not results. |
| `tools/`, `tests/` | CLI lookup, importing and validation. Run `python -m unittest discover -s tests` and `python tools/check_consistency.py`. |
| `docs/` | [Architecture](docs/architecture.md), [roadmap](docs/roadmap.md), and source handling notes. |

Independent research project, not affiliated with Y Combinator. This repo links to official sources; it does not mirror YC pages or assets.

## License

MIT — free to use, modify, and use commercially; just keep the author credit and a link to this repo.

See [LICENSE](LICENSE). Author: jaylooloomi · Repo: https://github.com/jaylooloomi/yc-startup-teardowns

[Founder scenarios and CLI examples](docs/agent-workflows.md) — `python tools/yc.py plan docs/founder-example.json --top 10`

[P9–P12 · Finance, founder fit, change tracking and evaluation](docs/agent-workflows.md) · [Example profile](docs/founder-personalized.json)

[Search pain points, generate ideas and adapt workflows across 24 sectors](docs/agent-workflows.md) · `python tools/yc.py ideas "hotel handover" --top 5`

[Demand evidence and rejection tests](reports/demand.md) · `python tools/yc.py review "客服工單分流"`

[Daily research briefs, local embedding search and AI ideation](docs/agent-workflows.md) · `python tools/yc.py daily`

[Demand coverage, private shortlists and product briefs](docs/agent-workflows.md) · [PRD](reports/prd-example.md)

[From idea to prototype and validation (P28–P34)](docs/agent-workflows.md#p28-本機-ai-直接生成-prd) · python tools/brief.py --help · python tools/decision.py --help

[Generate a venture plan](docs/agent-workflows.md#p37-整合企劃書) · [Example](reports/venture-example.md) · python tools/venture.py --help
