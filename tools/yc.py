"""Offline YC queries. Trends describe selected classifications only."""
import argparse
import json
import sys
from collections import Counter

from coverage_yc import expanded
from opportunities import CONFIG, rank
from research import DATA, read, records, roster

COMMANDS = ["status", "search", "company", "compare", "trends", "opportunities", "graph", "plan", "coverage", "taiwan", "finance", "track", "semantic", "ideas", "transfer", "demand", "dedup", "review", "daily", "vector", "invent", "prd", "evidence"]


# Only dispatch known scripts beside this file. Preserve their native output and exit codes.
ROUTES = {
    "workflow-check": "workflow_check", "source": "find_source", "research": "research", "ranking": "opportunities",
    "board": "board", "exchange": "idea_exchange", "brief": "brief",
    "decision": "decision", "venture": "venture", "benchmark": "benchmark",
    "daily-report": "daily", "startup": "startup", "brainstorm": "startup",
}
COMMANDS.extend(ROUTES)


def directory():
    sample = {(r["batch"], r["slug"]): r for r in expanded()}
    for b in read(DATA / "catalog/index.json")["batches"]:
        batch = b["batch"]
        for slug, row in roster(batch).items():
            yield sample.get((batch, slug)) or dict(batch=batch, slug=slug, company=row["company"],
                                                      source_url=row["source_url"], evidence_kind="listing")


def company(slug):
    hits = [r for r in directory() if r["slug"] == slug]
    if len(hits) != 1:
        raise ValueError(f"{slug}: {len(hits)} matches, inspect search results")
    return hits[0]


def competitors(query="", exact=False):
    archive = read(DATA.parent / "sources/taiwan/2026-12-20.json")
    return [dict(row, as_of=archive["as_of"]) for row in archive["items"]
            if (query in row["topics"] if exact else any(query.casefold() in v.casefold() for v in [row["name"], *row["topics"]]))]


def topics(taiwan=False, solo=False):
    config = read(CONFIG)
    if taiwan:
        config["weights"]["taiwan"] *= 2
    if solo:
        config["weights"]["solo"] *= 2
    return [dict(t, weights=config["weights"]) for t in rank(expanded(), config)["topics"]]


def trends(year):
    sample = list(records())
    for batch in sorted({r["batch"] for r in sample}):
        if year and int(batch[-2:]) + 2000 != year:
            continue
        rows = [r for r in sample if r["batch"] == batch]
        yield dict(batch=batch, assessed=len(rows), as_of=max(r["as_of"] for r in rows),
                   roles=Counter(r["agent_role"] for r in rows), borderline=sum(r["borderline"] for r in rows))


def search(query):
    for r in directory():
        text = " ".join(str(v) for v in r.values()).casefold()
        if query.casefold() in text or (query.casefold() == "customer support" and "客服" in text):
            yield r


def run(a):
    cmd = a.command
    if cmd == "taiwan":
        return competitors(a.args[0])
    if cmd == "coverage":
        return read(DATA / "coverage-2022-26.json")
    if cmd == "graph":
        key = a.args[0]
        links = read(DATA / "relationships.json")
        names = {r["topic"] for r in links if r["slug"] == key and "topic" in r}
        return [dict(view=name, **r) for name in ("problems", "personas", "workflows", "solutions",
                "competitors", "opportunities", "relationships") for r in read(DATA / (name + ".json"))
                if r.get("slug") == key or r.get("topic") in names or r.get("topic") == key]
    if cmd == "semantic":
        from discovery import retrieve
        return retrieve(*a.args)
    if cmd == "ideas":
        from discovery import generate
        return generate(*a.args)
    if cmd == "transfer":
        from discovery import transfer
        return transfer(*a.args)
    if cmd == "demand":
        from discovery import demand
        return demand(*a.args)
    if cmd == "dedup":
        from discovery import dedup
        return dedup(*a.args)
    if cmd == "review":
        from discovery import review
        return review(*a.args)
    if cmd == "daily":
        from daily import daily
        return daily(*a.args)
    if cmd == "vector":
        from local_ai import vector_search
        return vector_search(*a.args)
    if cmd == "invent":
        from local_ai import invent
        return invent(a.args[0], a.limit)
    if cmd == "prd":
        from brief import brief
        return [brief(a.args[0])]
    if cmd == "evidence":
        from coverage_yc import commercial
        return [r for r in commercial() if r["slug"] == a.args[0]]
    if cmd == "track":
        from tracker import track
        report = track()
        changes = report.pop("changes")
        return [dict(**report, **change) for change in changes] or [report]
    if cmd == "finance":
        from pathlib import Path
        from economics import scenario
        return [scenario(read(Path(a.args[0])))]
    if cmd == "plan":
        from pathlib import Path
        from founder import plans
        return plans(read(Path(a.args[0])))
    if cmd == "status":
        return [read(DATA / "agent-index.json")]
    if cmd == "search":
        return list(search(a.args[0]))
    if cmd in ("company", "compare"):
        return [company(s) for s in a.args]
    if cmd == "trends":
        return list(trends(a.year))
    return topics(bool(a.market), a.solo)


def main():
    if len(sys.argv) > 1 and sys.argv[1] in ROUTES:
        import subprocess
        from pathlib import Path
        script = Path(__file__).resolve().with_name(ROUTES[sys.argv[1]] + ".py")
        raise SystemExit(subprocess.call([sys.executable, "-X", "utf8", str(script), *sys.argv[2:]]))
    p = argparse.ArgumentParser(description=__doc__, epilog="Use yc.py COMMAND --help for delegated tools.")
    p.add_argument("--json-errors", action="store_true", help="Return JSON error details on stderr")
    p.add_argument("command", choices=COMMANDS)
    p.add_argument("args", nargs="*", help="query, company slug(s), profile path, daily date or source topic and target sector")
    p.add_argument("--market", choices=["taiwan"], help="double Taiwan weight")
    p.add_argument("--solo", action="store_true", help="double solo weight")
    p.add_argument("--year", type=int)
    p.add_argument("--limit", "--top", type=int)
    p.add_argument("--offset", type=int, default=0)
    p.add_argument("--fields", help="comma-separated keys")
    a = p.parse_args()
    if a.limit is None:
        a.limit = 3 if a.command == "invent" else 10
    if a.command == "invent" and (a.offset or not 1 <= a.limit <= 5):
        p.error("invent accepts --top 1..5 without --offset")
    if a.command == 'daily' and not a.args:
        a.args = ['today']
    if len(a.args) != {"semantic": 1, "ideas": 1, "transfer": 2, "demand": 1, "dedup": 1, "review": 1, "daily": 1, "vector": 1, "invent": 1, "prd": 1, "evidence": 1, "finance": 1, "taiwan": 1, "plan": 1, "graph": 1, "search": 1, "company": 1, "compare": 2}.get(a.command, 0):
        p.error("wrong number of arguments")
    if not 1 <= a.limit <= 100 or a.offset < 0:
        p.error("limit must be 1..100 and offset nonnegative")
    if (a.year is not None and a.command != "trends") or ((a.market or a.solo) and a.command != "opportunities"):
        p.error("year applies to trends, market and solo to opportunities")
    rows = run(a)
    page = rows[a.offset:a.offset + a.limit]
    if a.command in ("semantic", "ideas", "invent"):
        from idea_exchange import normalize
        page = [normalize(row) for row in page]
    if a.fields:
        page = [{k: r.get(k) for k in a.fields.split(",")} for r in page]
    print(json.dumps(dict(total=len(rows), offset=a.offset, items=page), ensure_ascii=False))


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf8")
    if "--json-errors" in sys.argv[1:]:
        import subprocess
        args = [x for x in sys.argv[1:] if x != "--json-errors"]
        run_result = subprocess.run([sys.executable, "-X", "utf8", __file__, *args],
                                    stderr=subprocess.PIPE, encoding="utf8", errors="replace")
        if run_result.returncode:
            message = (run_result.stderr.strip().splitlines() or ["Command failed"])[-1]
            code, hint = "invalid_input", "Check command help and required fields."
            for marker, label, action in [
                    ("No local matches", "no_match", "Try a workflow keyword or a listed company slug."),
                    ("File exists", "output_exists", "Choose a new output path."),
                    ("No such file", "missing_file", "Check the input file path."),
                    ("Unknown title", "unknown_title", "Use semantic search or supply full Idea JSON."),
                    ("Ollama", "model_unavailable", "Check local Ollama and installed models.")]:
                if marker.lower() in message.lower():
                    code, hint = label, action
                    break
            print(json.dumps(dict(error=dict(code=code, message=message, hint=hint)), ensure_ascii=False),
                  file=sys.stderr)
        sys.exit(run_result.returncode)
    try:
        main()
    except (ValueError, OSError) as exc:
        sys.exit(str(exc))
