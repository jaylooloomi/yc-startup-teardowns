"""Research a query offline. Use --full for the selected idea's plan and PRD."""
import argparse
import json
from pathlib import Path

from priority import prioritize, gaps
from brief import resolve_item
from decision import KEYS, market, matrix
from discovery import challenge, dedup, generate, retrieve
from economics import scenario
from idea_exchange import normalize
from research import ROOT, read
from venture import business, competition, plan


def startup(query, limit=5, full=False, weights=None, profile=None, market_data=None, board=None):
    if not query.strip() or not 1 <= limit <= 25:
        raise ValueError("Supply a query and limit from 1 to 25")
    if market_data is not None and not full:
        raise ValueError("Market data requires full mode")
    matches = {r["title"]: r for r in retrieve(query)}
    candidates = {r["idea_id"]: r for r in map(normalize, generate(query))}
    if not candidates:
        raise ValueError("No local matches. Try a workflow keyword such as 旅館 or hotel handover.")
    scores = matrix([], [1]*5 if weights is None else weights, {}, list(candidates.values()))
    ranked = prioritize(scores.pop("ranking"), candidates, profile, board)
    if ranked[0]["score"] is None:
        raise ValueError("No weighted evidence. Include ease, taiwan or solo in weights.")
    selected = ranked[:limit]
    items = [candidates[r["idea_id"]] for r in selected]
    checks = dedup("|".join(r["title"] for r in items))
    finance = scenario(profile) if profile is not None and "finance" in profile else None
    analysis = {}
    for item in items:
        seed = item["seed"]
        if seed not in analysis:
            analysis[seed] = challenge(matches[seed], finance)
    for row, item in zip(selected, items):
        row["research_gaps"] = gaps(row, analysis[item["seed"]], item)
    top = items[0]
    b = resolve_item(top)
    ties = sum(r["score"] == ranked[0]["score"] for r in ranked)
    result = dict(query=query, status="proposed", mode="offline", total=len(ranked), items=items,
                  matrix=dict(scores, ranking=selected), overlap=checks, research=analysis,
                  selected_id=top["idea_id"], tied_for_first=ties, competition=competition(b),
                  selection="依提案可行性、母題訊號與選用偏好排序，同分以題名排序。首筆供研究，未證明需求或付費。"
                            "財務假設不參與排序，請先查看各母題的風險及停止條件。")
    if full or finance is not None:
        inputs = read(ROOT / "docs/founder-example.json") if finance is None else profile
        result.update(example_profile=finance is None, business=business(b, inputs))
        if full:
            result.update(prd=b, markdown=plan(b, result, inputs, market_data),
                          market=market(market_data) if market_data is not None else None)
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("query")
    parser.add_argument("--top", type=int, default=5)
    parser.add_argument("--weights", type=int, nargs=5, metavar=KEYS)
    parser.add_argument("--profile", type=Path)
    parser.add_argument("--board", type=Path)
    parser.add_argument("--market", type=Path)
    parser.add_argument("--full", action="store_true")
    parser.add_argument("--output", type=Path, help="New directory for research JSON, shortlist and optional plan")
    args = parser.parse_args()
    try:
        result = startup(args.query, args.top, args.full, args.weights,
                         read(args.profile) if args.profile else None,
                         read(args.market) if args.market else None, read(args.board) if args.board else None)
        if args.output:
            args.output.mkdir(parents=True, exist_ok=False)
            for name, obj in (("research.json", result), ("ideas.json", dict(items=result["items"]))):
                (args.output / name).write_text(json.dumps(obj, ensure_ascii=False, indent=2), encoding="utf8")
            if args.full:
                (args.output / "plan.md").write_text(result["markdown"], encoding="utf8")
            result = dict(directory=str(args.output), selected_id=result["selected_id"],
                          count=len(result["items"]), tied_for_first=result["tied_for_first"])
        print(json.dumps(result, ensure_ascii=False))
    except (OSError, ValueError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
