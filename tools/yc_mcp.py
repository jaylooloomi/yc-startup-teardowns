"""Read-only local stdio server. Install requirements-mcp.txt first."""
from itertools import islice

from mcp.server.fastmcp import FastMCP

from research import DATA, ROOT, read
from coverage_yc import commercial, expanded as records
from yc import company, competitors, search, topics, trends

app = FastMCP("YC research")


@app.tool()
def search_companies(query: str, limit: int = 10, offset: int = 0) -> list[dict]:
    """Search local records and return up to 100 companies."""
    if offset < 0 or not 1 <= limit <= 100:
        raise ValueError("invalid pagination")
    return list(islice(search(query), offset, offset + limit))


@app.tool()
def taiwan_competitors(query: str) -> list[dict]:
    """Search local Taiwan product alternatives by title or name."""
    return competitors(query)


@app.tool()
def get_company(slug: str) -> dict:
    """Retrieve one company by exact slug."""
    return company(slug)


@app.tool()
def compare_companies(first: str, second: str) -> list[dict]:
    """Return two company profiles in request order."""
    return [company(first), company(second)]


@app.tool()
def find_similar_companies(slug: str) -> list[dict]:
    """Find sample peers sharing a workflow or inferred industry and buyer."""
    base = company(slug)
    peers = {s for t in topics() if slug in t["members"] for s in t["members"]}
    matches = []
    for r in records():
        if r["slug"] == slug:
            continue
        shared = r["slug"] in peers
        if shared or all(r[k] != "unknown" and r[k] == base.get(k) for k in ("industry", "customer")):
            matches.append(dict(slug=r["slug"], workflow_match=shared, source=r["source_url"]))
    return sorted(matches, key=lambda x: not x["workflow_match"])[:20]


@app.tool()
def discover_pain_points(query: str = "") -> list[dict]:
    """Search Chinese topic and pain hypotheses."""
    return [r for r in read(DATA / "problems.json") if query in r["topic"] or query in r["hypothesis"]]


@app.tool()
def get_market_trends(year: int) -> list[dict]:
    """Count roles in the classified sample for the year."""
    return list(trends(year))


@app.tool()
def rank_opportunities(taiwan: bool = False, solo: bool = False) -> list[dict]:
    """Rank hypotheses with optional doubled market and solo weights."""
    return topics(taiwan, solo)


@app.tool()
def generate_mvp_plan(title: str) -> dict:
    """Propose a prototype test for a ranked title."""
    for t in topics():
        if t["title"] == title:
            return dict(status="proposed", prototype=t["task"], baseline=t["baseline"], stop=t["stop"],
                        test="5 位使用者各測 3 筆合成案例，耗時中位數降低 30% 且正確率不下降")
    raise ValueError("unknown title")


@app.tool()
def get_evidence(slug: str) -> dict:
    """Return directory source and archived commercial review when present."""
    review = next((r for r in commercial() if r["slug"] == slug), None)
    return dict(profile=company(slug), archive_date=review and review["as_of"], review=review)


@app.tool()
def semantic_search(query: str, limit: int = 5) -> list[dict]:
    """Search workflow concepts, pain points and linked YC examples in Chinese or English."""
    from discovery import retrieve
    if not 1 <= limit <= 20:
        raise ValueError("limit must be 1..20")
    from idea_exchange import normalize
    return [normalize(row) for row in retrieve(query)[:limit]]


@app.tool()
def generate_ideas(query: str, limit: int = 5) -> list[dict]:
    """Generate testable product hypotheses with proposed MVPs, guardrails and references."""
    from discovery import generate
    if not 1 <= limit <= 20:
        raise ValueError("limit must be 1..20")
    from idea_exchange import normalize
    return [normalize(row) for row in generate(query)[:limit]]


@app.tool()
def transfer_pattern(source: str, target: str, limit: int = 5) -> list[dict]:
    """Adapt a workflow mechanism to a different sector and cite both contexts."""
    from discovery import transfer
    if not 1 <= limit <= 20:
        raise ValueError("limit must be 1..20")
    return transfer(source, target)[:limit]


@app.tool()
def market_signals(query: str, limit: int = 5) -> list[dict]:
    """Return dated public threads and distinguish direct reports from adjacent evidence."""
    from discovery import demand
    if not 1 <= limit <= 20:
        raise ValueError("limit must be 1..20")
    return demand(query)[:limit]


@app.tool()
def check_duplicates(query: str, limit: int = 5) -> list[dict]:
    """Check idea titles separated by | or list overlapping catalog proposals with *."""
    from discovery import dedup
    if not 1 <= limit <= 20:
        raise ValueError("limit must be 1..20")
    return dedup(query)[:limit]


@app.tool()
def challenge_idea(query: str, limit: int = 5) -> list[dict]:
    """Identify assumptions, alternatives, overlap and rejection tests before investment."""
    from discovery import review
    if not 1 <= limit <= 20:
        raise ValueError("limit must be 1..20")
    return review(query)[:limit]


@app.tool()
def daily_inspiration(day: str = "today") -> list[dict]:
    """Three rotating proposals, for Taipei today or YYYY-MM-DD."""
    from daily import daily
    return daily(day)


@app.tool()
def vector_search_ideas(query: str, limit: int = 5) -> list[dict]:
    """Hybrid embedding search over 100 topics. Requires local Ollama."""
    from local_ai import vector_search
    if not 1 <= limit <= 20:
        raise ValueError("limit must be 1..20")
    return vector_search(query)[:limit]


@app.tool()
def invent_ideas(query: str, limit: int = 3) -> list[dict]:
    """Use installed local Ollama models for fresh cross-sector proposals. Limit 1–5."""
    from local_ai import invent
    from idea_exchange import normalize
    return [normalize(row) for row in invent(query, limit)]


@app.tool()
def draft_prd(title: str) -> dict:
    """Draft MVP scope, sources and ordered tasks for a catalog topic or idea title."""
    from brief import brief
    return brief(title)


@app.tool()
def exchange_ideas(ideas: list[str | dict]) -> dict:
    """Normalize catalog titles or saved proposals into Idea v1 items."""
    from idea_exchange import normalize
    items = [normalize(r) for r in ideas]
    if not items or len({r["idea_id"] for r in items}) != len(items):
        raise ValueError("Provide distinct ideas")
    return dict(items=items)


@app.tool()
def product_files(idea: str | dict, scaffold: bool = False) -> dict:
    """Return PRD, SQL, API and Codex tasks as filename-to-text. Optionally include MVP source."""
    from pathlib import Path
    from tempfile import TemporaryDirectory
    from brief import resolve_item, markdown
    from delivery import bundle, scaffold as build
    b = resolve_item(idea)
    with TemporaryDirectory() as folder:
        path = Path(folder) / "product"
        (build if scaffold else bundle)(b, path, markdown(b))
        return {f.name: f.read_text("utf8") for f in sorted(path.iterdir())}


@app.tool()
def evaluate_trials(events: list[dict]) -> dict:
    """Replay supplied plan/result events in order. No access to the private trial log."""
    from pathlib import Path
    from tempfile import TemporaryDirectory
    from trials import history
    with TemporaryDirectory() as folder:
        rows = []
        for event in events:
            rows = history(event, Path(folder) / "replay.sqlite")
        return dict(items=rows, persisted=False)


@app.tool()
def compare_ideas(ideas: list[str | dict], weights: list[int] | None = None,
                  custom: dict | None = None, events: list[dict] | None = None) -> dict:
    """Score titles or Idea v1 items. Weights follow ease, payment, space, taiwan, solo."""
    from decision import matrix
    from trials import adjust
    result = matrix([i for i in ideas if isinstance(i, str)], [1]*5 if weights is None else weights,
                    custom or {}, [i for i in ideas if isinstance(i, dict)])
    return adjust(result, evaluate_trials(events)["items"]) if events else result


@app.tool()
def size_market(data: dict) -> dict:
    """Estimate TAM/SAM/SOM from scope, HTTPS source, period, units and pricing assumptions."""
    from decision import market
    return market(data)


@app.tool()
def venture_plan(idea: str | dict, profile: dict | None = None, market_data: dict | None = None) -> dict:
    """Generate competition, pricing and Markdown plan. Omitted profile uses example assumptions."""
    from brief import resolve_item
    from venture import competition, business, plan
    b = resolve_item(idea)
    inputs = read(ROOT / "docs/founder-example.json") if profile is None else profile
    result = dict(title=b["title"], competition=competition(b), business=business(b, inputs),
                  example_profile=profile is None)
    result["markdown"] = plan(b, result, inputs, market_data)
    return result


@app.tool()
def research_snapshot(view: str = "status", key: str = "", offset: int = 0, limit: int = 10) -> dict:
    """Page through status, coverage, track or graph. Graph requires a topic or slug as key."""
    from argparse import Namespace
    from yc import run
    if view not in ("status", "coverage", "track", "graph") or (view == "graph") != bool(key):
        raise ValueError("Use status, coverage, track or graph with a key only for graph")
    if offset < 0 or not 1 <= limit <= 100:
        raise ValueError("Invalid pagination")
    rows = run(Namespace(command=view, args=[key]))
    return dict(total=len(rows), offset=offset, items=rows[offset:offset+limit])


@app.tool()
def founder_scenarios(profile: dict, limit: int = 3) -> dict:
    """Rank feasible founder plans from an inline profile, plus finance when provided."""
    from founder import plans
    from economics import scenario
    if not 1 <= limit <= 100:
        raise ValueError("Invalid limit")
    rows = plans(profile)
    return dict(total=len(rows), items=rows[:limit], finance=scenario(profile) if "finance" in profile else None)


@app.tool()
def startup_research(query: str, limit: int = 5, full: bool = False, weights: list[int] | None = None,
                     profile: dict | None = None, market_data: dict | None = None,
                     board: dict | None = None) -> dict:
    """Offline ranked shortlist, demand, overlap and risks. Full adds PRD, finance and Markdown plan."""
    from startup import startup
    return startup(query, limit, full, weights, profile, market_data, board)


if __name__ == "__main__":
    app.run(transport="stdio")
