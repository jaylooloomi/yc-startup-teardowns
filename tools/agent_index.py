"""Refresh local agent entry points. Use --check for drift detection."""
import json
import subprocess
import sys
import re

from research import DATA, ROOT, read, records, roster


ROUTES = {
    "workflow_check": ("Check every authored startup workflow", "", "JSON with per-study results", []),
    "startup": ("Research, rank and draft a plan", '"台灣小型旅館" --full', "JSON or new directory", ["decision", "brief"]),
    "idea_exchange": ("Normalize titles and saved ideas", '"房務交班清單"', "items[] per data/idea.schema.json", ["decision", "brief", "venture"]),
    "find_source": ("Locate dated YC records", "--batch W27 --catalog", "JSON", ["yc"]),
    "research": ("Audit cohort evidence", "--help", "Depends on subcommand", []),
    "opportunities": ("Inspect scoring rules", "--help", "See CLI help", ["yc"]),
    "yc": ("Search and brainstorm", 'ideas "房務交班清單"', "items[] with total and offset", ["brief", "venture"]),
    "daily": ("Daily inspiration", "--help", "Markdown", ["yc"]),
    "benchmark": ("Check retrieval accuracy", "--help", "JSON", []),
    "board": ("Private shortlist", "--help", "Local board", []),
    "brief": ("PRD, specs, Codex tasks or MVP", '"房務交班清單"', "Markdown or new directory", ["venture"]),
    "decision": ("Compare, size markets or track trials", "--market sources/market/tw-hotels.json", "JSON", ["venture"]),
    "venture": ("Competition, pricing and plan", '"房務交班清單" --profile docs/founder-example.json',
                "JSON or new Markdown file with --plan", []),
}


def outputs():
    from graph import views
    from yc import COMMANDS, ROUTES as aliases
    for name, rows in views().items():
        yield DATA / (name + ".json"), json.dumps(rows, ensure_ascii=False, indent=2) + "\n"
    catalog = read(DATA / "catalog/index.json")
    reviewed = read(ROOT / "sources/yc/W27/manifest.json")
    rows = list(records())
    ranking = read(ROOT / "reports/opportunity-ranking.json")
    index = {
        "schema_version": 1,
        "catalog": ["data/catalog/index.json", catalog["total"], catalog["as_of"], "historical listings"],
        "reviewed": ["sources/yc/W27/manifest.json", len(reviewed["sources"]), reviewed["as_of"], "W27 manifest only"],
        "taiwan": ["sources/taiwan/2026-12-20.json", len(read(ROOT / "sources/taiwan/2026-12-20.json")["items"]), "2026-12-20", "Taiwan offers and substitutes"],
        "coverage": ["data/coverage-2022-26.json", len(read(DATA / "coverage-2022-26.json")), "2026-12-20", "2022–26 sample plus machine inference"],
        "sample": ["data/classifications", len(rows), max(r["as_of"] for r in rows), "inferred company labels"],
        "demand": ["sources/demand/discussions.json", len(read(ROOT / "sources/demand/discussions.json")["items"]), "2026-12-20", "discussion links, including adjacent evidence"],
        "topics": ["reports/opportunity-ranking.json", len(ranking["topics"]), ranking["as_of"], "research priorities"],
        "teardowns": ["data/index.json", len(read(DATA / "index.json")), None, "authored analyses"],
    }
    commands = {}
    for name, (purpose, example, result, next_tools) in ROUTES.items():
        path = f"tools/{name}.py"
        if (ROOT / path).exists():
            help_text = subprocess.check_output([sys.executable, path, "--help"], cwd=ROOT,
                                                encoding="utf8")
            commands[path] = dict(purpose=purpose, example=f"python {path} {example}", result=result,
                                  next_tools=[f"tools/{n}.py" for n in next_tools], commands=COMMANDS if name == "yc" else (
                "query report dashboard sample blind compare".split() if name == "research" else []), input="CLI arguments", output="Markdown" if name in ("daily", "brief") else "JSON by default" if name != "research"
                                  else "query JSON, report Markdown, dashboard HTML, review CSV",
                                  arguments=sorted(set(re.findall(r"--[a-z][a-z-]*", help_text))))
    for alias, module in aliases.items():
        route = commands[f"tools/{module}.py"]
        route.setdefault("entry", f"python tools/yc.py {alias}")
        if module == "startup":
            route.setdefault("aliases", []).append(alias)
    for name, obj in (("agent-index", index), ("capabilities", commands)):
        yield DATA / (name + ".json"), json.dumps(obj, ensure_ascii=False, indent=2) + "\n"
    stats = " · ".join(f"{key} {value[1]}" for key, value in index.items() if isinstance(value, list))
    stats += f" · W27 union {len(roster('W27'))}"
    for name in ("README.md", "README.zh-TW.md"):
        path = ROOT / name
        lines = path.read_text(encoding="utf8").splitlines()
        for i, line in enumerate(lines):
            if line.startswith("<!-- agent-stats -->"):
                lines[i] = "<!-- agent-stats --> " + stats
        yield path, "\n".join(lines) + "\n"


if __name__ == "__main__":
    for path, content in outputs():
        if "--check" in sys.argv:
            if path.read_text(encoding="utf8") != content:
                raise SystemExit(f"Stale {path}")
        else:
            path.write_text(content, encoding="utf8")
