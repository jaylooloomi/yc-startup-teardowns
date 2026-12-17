# YC Startup Teardowns｜YC 新創拆解

**Not sure what to build? Start with the latest YC startups.** Break down what they're building, borrow a pattern worth trying, and turn it into an idea you can actually test.

**想不到下一個點子？** 從最新一批 YC 新創開始拆解：看看它為什麼選這個問題、哪個做法值得借，然後把靈感變成一個能驗證的點子。每篇都分清楚公開證據、編輯推論和實驗結果。

Independent research. Not affiliated with Y Combinator.

**Turn YC startups into ideas you can test, with reusable tools for AI agents.**

## Start here: 2027 and 2026｜先看最新兩年

| Priority | YC cohorts | Where to start |
|---|---|---|
| **2027 · 最新** | **Winter 2027 (W27)** first. Other 2027 cohorts are shown only as they appear publicly. | [W27 official source links](sources/yc/W27/manifest.json) · [W27 teardowns](batches/W27/) |
| **2026 · 近期** | **Fall → Summer → Spring → Winter 2026** | [YC official directory](https://www.ycombinator.com/companies). Historical index integration is shown separately from individually checked reviews. |

The latest cohorts are the starting point, not a promise that an upcoming cohort is complete.

## Winter 2027 · first three studies

| Company | Product wedge | Experiment status |
|---|---|---|
| [Plyxl](batches/W27/plyxl.md) | Turn a shop's existing workflow into custom software | Proposed |
| [Operon](batches/W27/operon.md) | Make plant drawings usable across documents and revisions | Proposed |
| [AgentWeb](batches/W27/agentweb.md) | Turn repeated authorized website actions into callable tools | Proposed |

These are three selected cases, not an estimate for the batch. See [the study index](data/index.json).

## Repository layout｜專案資料夾

| Path | Purpose |
|---|---|
| `data/index.json` | Index of published teardowns, not a complete YC company directory. |
| `sources/` | Public source links and coverage manifests, not mirrored site pages. |
| `batches/W27/` | Authored company teardowns ordered by cohort; imports never overwrite these. |
| `experiments/` | Separately dated experiment proposals, methods, and results. |
| `tools/` | Command-line collection and archive tooling written for agents and humans. |
| `skills/product-teardown/` | Reusable workflow for extracting features, strengths, tradeoffs, cohort trends, and validation plans. |
| `tests/` | Offline tests and synthetic fixtures. |
| `docs/` | Usage, provenance, and source handling details. |
| `raw/` | Local ignored area for full captures you are authorized to possess; not a public mirror. |

### Source coverage

The initial public source manifest contains six independently reviewed W27 source links; this is not the full W27 or historical directory. Keep authorization records with any local source export and verify permission to redistribute before putting any source bytes in a public repository. [YC's terms](https://www.ycombinator.com/legal/) restrict scraping and copying without express authorization.

## Use it with an agent

- **Find sources (offline):** run `python tools/find_source.py plyxl --batch W27` or `python tools/find_source.py agent-infra --batch W27`. Read the returned `source_url` for the original on YC when needed. The [source manifest](sources/yc/W27/manifest.json) also works directly as a JSON input; it does not contain YC's original pages. For materials you are authorized to collect, see [archive notes](docs/yc-collection.md).
- **Analyze:** load [the portable Agent Skill](skills/product-teardown/SKILL.md) in your client or ask the agent to read it. Its method is source-independent; the YC CLI is one input adapter.
- **Verify:** `python -m unittest discover -s tests -v`. Fixtures verify the parser and safety properties without network calls. Live fetching requires access to official YC pages.
- **Keep findings:** source snapshots and generated indexes must not overwrite authored analyses or experiment results. Do not treat a company claim as an experiment result.
