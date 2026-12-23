<h1 align="center">YC Startup Teardowns</h1>

<p align="center">
  <b>Out of startup ideas? Give your agent a YC company to take apart, then turn one of its choices into an idea you can test.</b>
</p>

<p align="center">
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-blue" alt="license MIT"></a>
  <img src="https://img.shields.io/badge/platform-Windows%20%7C%20Linux-lightgrey" alt="platform Windows | Linux">
  <img src="https://img.shields.io/badge/Python-3.12-3776AB" alt="Python 3.12">
  <a href="skills/product-teardown/SKILL.md"><img src="https://img.shields.io/badge/Claude%20Code-skill-D97757" alt="Claude Code skill"></a>
  <a href="tests"><img src="https://img.shields.io/badge/tests-89%20passing-brightgreen" alt="tests 89 passing"></a>
  <a href="README.zh-TW.md"><img src="https://img.shields.io/badge/lang-繁體中文-green" alt="繁體中文"></a>
</p>

<p align="center"><img src="docs/images/yc-teardowns-hero.png" alt="Illustration on a dark navy background: a stack of startup evidence cards on the left with rocket, growth-chart and cloud icons and a blueprint; a small friendly robot with a magnifying glass in the middle; a stack of colored layers (gear, link, check) in the center; and on the right a glowing lightbulb above two monitors and a lab bench with flasks and a chart. Arrows show the flow from evidence to analysis to a test idea." width="900"></p>

<p align="center"><a href="https://cdn.jsdelivr.net/gh/jaylooloomi/yc-startup-teardowns@main/docs/media/yc-teardowns-intro-en.mp4"><img src="docs/media/yc-teardowns-demo-en.gif" width="720" alt="Animated demo: a terminal runs find_source.py plyxl --batch W27 and shows Plyxl&#39;s official source_url, then the four-step usage flow lights up one step at a time."></a><br><sub>▶ Click for the full video with music</sub></p>

## Use cases

| Situation | What to do | Why it fits |
|---|---|---|
| 💡 **Looking for an idea** | Ask your agent to teardown one company in `W27` | Each teardown ends with a feature list and a test you can run, not just a summary |
| 🔍 **Competitor or pattern research** | Pull a cohort list with `find_source.py --catalog` | Gives you dated company lists and official links to check |
| 📊 **Tracking a cohort trend** | Read the reports in [`reports/`](reports/) | Each report states its denominator and sampling rule |
| 🧪 **Checking a claim before you build** | Open an [experiment](experiments/) and run it | Hypothesis, baseline and threshold are set before the run |

## Install

**Requires:** Python 3.12 or newer and Git. The tools use only the Python standard library, so there is nothing to `pip install`.

```sh
git clone https://github.com/jaylooloomi/yc-startup-teardowns.git
cd yc-startup-teardowns
python tools/find_source.py --list-batches
```

If the last command prints JSON with batch names and counts, the setup works.

![Terminal output of python tools/find_source.py --list-batches: a JSON object with schema_version, as_of 2026-12-14, total 6417 and a batches list whose first entry is W27, Winter 2027, with count 30.](docs/images/cli-list-batches.png)

## Usage

```sh
python tools/find_source.py --list-batches            # batch names, paths and counts
python tools/find_source.py --batch W27 --catalog     # dated company list for Winter 2027
python tools/find_source.py plyxl --batch W27         # one company, with its official source_url
python tools/find_source.py --batch F26 --catalog     # Fall 2026 list
```

Output is JSON on stdout. An invalid batch exits nonzero. Lookups run locally and do not fetch YC pages.

![Terminal output of python tools/find_source.py --batch W27 --catalog: the opening JSON fields, including source_dates, indexed_count 34 and the first match, AgentWeb, with its ycombinator.com source_url.](docs/images/cli-w27-lookup.png)

For an agent, start with [AGENTS.md](AGENTS.md), then load the [product teardown skill](skills/product-teardown/SKILL.md). The skill asks the agent to mark every material statement as **observed**, **claimed**, **inferred**, or **unknown**.

## Agent tools (CLI and MCP)

Beyond lookup, `tools/yc.py` runs offline research, idea and planning commands. The [agent workflow guide](docs/agent-workflows.md) has the full list.

<!-- agent-stats --> catalog 6417 · reviewed 9 · taiwan 68 · coverage 3189 · sample 680 · demand 101 · topics 100 · teardowns 17 · W27 union 34

- [Agent guide](llms.txt) · [Idea studio](docs/index.html) — download this single HTML file and open it locally.
- [Founder scenarios and CLI examples](docs/agent-workflows.md) — `python tools/yc.py plan docs/founder-example.json --top 10`
- [Finance, founder fit, change tracking and evaluation](docs/agent-workflows.md) · [Example profile](docs/founder-personalized.json)
- [Search pain points, generate ideas and adapt workflows across 24 sectors](docs/agent-workflows.md) · `python tools/yc.py ideas "hotel handover" --top 5`
- [Demand evidence and rejection tests](reports/demand.md) · `python tools/yc.py review "客服工單分流"`
- [Daily research briefs, local embedding search and AI ideation](docs/agent-workflows.md) · `python tools/yc.py daily`
- [Demand coverage, private shortlists and product briefs](docs/agent-workflows.md) · [PRD](reports/prd-example.md)
- [From idea to prototype and validation (P28–P34)](docs/agent-workflows.md#p28-本機-ai-直接生成-prd) · `python tools/brief.py --help` · `python tools/decision.py --help`
- [Generate a venture plan](docs/agent-workflows.md#p37-整合企劃書) · [Example](reports/venture-example.md) · `python tools/venture.py --help`

[Opportunity scoring](docs/opportunities.md) is also available as a standalone report.

## Field-tested

What the repository has actually run, as of 2026-12-20. Nothing here is a measured result for a startup's product.

- **Tests:** `python -m unittest discover -s tests` ran 89 tests, all passing (local run on Python 3.14.2, Windows).
- **Teardowns:** 17 company teardowns, all from the Winter 2027 batch, live in [`batches/W27/`](batches/W27/).
- **Experiments:** [`experiments/`](experiments/) holds one prepared experiment (Plyxl, single-job record). Each of the 17 teardowns in `data/index.json` has `experiment_status` set to `proposed`. **None has been executed**, so no experiment result is claimed.
- **Catalog:** the snapshot dated 2026-12-14 lists 6,417 distinct records from 2005 to 2027, and 854 companies from the 2026 batches. These are snapshot counts, not a claim of live completeness.

## Why

Most startup lists tell you *who* is in a batch. They rarely tell you *what* a company did that you could copy, or how you would know whether it worked. This repo takes a single company, separates what its sources say from what you infer, and ends with a test that could fail.

## How it works

![Four steps: find the source with find_source.py, read the evidence and tag each statement, write the teardown with the product-teardown skill, and design a falsifiable test that stays proposed until a dated run is recorded.](docs/images/usage-flow.svg)

1. **Find the source.** `find_source.py` looks up the company in the local catalog and returns the official YC URL.
2. **Read the evidence.** Open the source only when you need current evidence. Each claim gets a tag.
3. **Write the teardown.** The skill covers features, strengths, tradeoffs and design patterns. Teardowns are saved under [`batches/`](batches/).
4. **Design a test.** A test has a hypothesis, a baseline and a threshold written before the run. It stays `proposed` until someone runs it and records the result in [`experiments/`](experiments/).

## Works well with

- **AI coding agents** that read [AGENTS.md](AGENTS.md). The skill file uses the `SKILL.md` format for Claude Code. Other agents have not been tested.
- **Spreadsheets and notebooks.** The catalog is plain JSON, and the research tools write CSV and Markdown.

## Compatibility

| Item | Status |
|---|---|
| Python | 3.12 in CI; 3.14.2 used for the local test run |
| Operating systems | Windows (local test run); Linux (`ubuntu-latest` in CI) |
| Dependencies | Python standard library only |

## What's in the box

| Path | Use it for |
|---|---|
| `data/catalog/` | Machine-readable company and cohort index with source URLs. |
| `sources/yc/` | Individually checked official source links, with provenance. |
| `batches/`, `data/index.json` | Original teardowns and their index. |
| `reports/` | Cohort trend reports with stated denominators, e.g. [W27 agent infrastructure](reports/W27-agent-infra.md). |
| `skills/` | Reusable analysis: product wedge, features, strengths, patterns, and feasibility. |
| `experiments/` | Testable hypotheses and evidence. Proposals are not results. |
| `tools/`, `tests/` | CLI lookup, importing and validation. |
| `tools/yc.py` | Single CLI for offline research, ideas, plans and PRDs. See [agent workflows](docs/agent-workflows.md). |
| `docs/` | [Architecture](docs/architecture.md), [research tools](docs/research.md), [opportunity scoring](docs/opportunities.md), [roadmap](docs/roadmap.md). |

Validate with:

```sh
python -m unittest discover -s tests
python tools/check_consistency.py
```

## FAQ

**Is this affiliated with Y Combinator?**
No. This is an independent research project. It links to official YC pages and does not mirror them or their assets.

**Does it scrape YC?**
The lookup commands read only local files. The repo does not bulk-scrape or mirror YC pages.

**Is the company list complete?**
No. The catalog is a dated snapshot of previously indexed public directory records. It is not asserted to be complete or current.

**Does a teardown prove a company's product works?**
No. A teardown describes what sources say and what can be inferred. Company claims are kept separate, and nothing in the repo has been validated with users.

**Where are the results?**
There are none yet. The one prepared experiment (Plyxl) and all 17 `experiment_status` entries are still `proposed`. A result is recorded only after a dated run.

## Limitations

- The catalog reflects the 2026-12-14 snapshot. Companies added, removed or changed after that date are not reflected.
- Only the Winter 2027 batch has teardowns.
- The reviewed source manifest is a separate, smaller set of individually checked companies.
- Experiments are proposals. Nothing has been run.
- Cohort trend reports depend on the sampling rules stated in each report. Some classifications are still awaiting independent review.

## Contributing

There is no separate contributing guide yet. Before opening a pull request:

1. Run `python -m unittest discover -s tests` and `python tools/check_consistency.py`.
2. Keep new evidence in `sources/`, teardowns in `batches/`, and test records in `experiments/`.
3. Do not overwrite existing research by re-importing data, and do not add private material.

See [AGENTS.md](AGENTS.md) for the full working rules.

## License

MIT — free to use, modify, and use commercially, as long as you keep the author credit and a link to this repo.

See [LICENSE](LICENSE). Author: jaylooloomi · Repo: https://github.com/jaylooloomi/yc-startup-teardowns
