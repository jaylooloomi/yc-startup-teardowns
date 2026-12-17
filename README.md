# YC Startup Teardowns｜YC 新創拆解

**Not sure what to build? Start with the latest YC startups.** Break down what they're building, borrow a pattern worth trying, and turn it into an idea you can actually test.

**想不到下一個點子？** 從最新一批 YC 新創開始拆解：看看它為什麼選這個問題、哪個做法值得借，然後把靈感變成一個能驗證的點子。每篇都分清楚公開證據、編輯推論和實驗結果。

Independent research. Not affiliated with Y Combinator.

## Winter 2027 · first three studies

| Company | Product wedge | Experiment status |
|---|---|---|
| [Plyxl](batches/W27/plyxl.md) | Turn a shop's existing workflow into custom software | Proposed |
| [Operon](batches/W27/operon.md) | Make plant drawings usable across documents and revisions | Proposed |
| [AgentWeb](batches/W27/agentweb.md) | Turn repeated authorized website actions into callable tools | Proposed |

These are three selected cases, not an estimate for the batch. See [the study index](data/index.json).

## Use it with an agent

- **Collect:** `python tools/collect_yc.py plyxl --live` retrieves one public YC profile and emits JSON. See [CLI and offline fixtures](docs/yc-collection.md).
- **Analyze:** load [the portable Agent Skill](skills/product-teardown/SKILL.md) in your client or ask the agent to read it. Its method is source-independent; the YC CLI is one input adapter.
- **Verify:** `python -m unittest discover -s tests -v`. Fixtures verify the parser and safety properties without network calls. Live fetching requires access to official YC pages.
- **Keep findings:** source snapshots and generated indexes must not overwrite authored analyses or experiment results. Do not treat a company claim as an experiment result.
