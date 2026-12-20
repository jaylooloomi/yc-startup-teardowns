"""Compare catalog titles or custom scorecards. All results are research hypotheses."""
import argparse
import json
from pathlib import Path

from research import ROOT, read

KEYS = ("ease", "payment", "space", "taiwan", "solo")


def matrix(titles, weights, custom):
    if len(titles) < 2 or len(set(titles)) != len(titles):
        raise ValueError("Choose at least two distinct titles")
    if len(weights) != len(KEYS) or min(weights) < 0 or not sum(weights):
        raise ValueError("Expected five nonnegative weights with positive sum")
    catalog = {r["title"]: r for r in read(ROOT / "reports/opportunity-ranking.json")["topics"]}
    if not isinstance(custom, dict) or catalog.keys() & custom.keys():
        raise ValueError("Use distinct custom titles")
    rows = []
    for title in titles:
        ref = catalog.get(title, {})
        values = ref.get("values", custom.get(title))
        if not title.strip() or not isinstance(values, dict) or set(values) != set(KEYS) or any(
                type(v) is not int or not 1 <= v <= 5 for v in values.values()):
            raise ValueError(f"Unknown title or invalid 1–5 scores: {title}")
        parts = {k: values[k] * 20 * w / sum(weights) for k, w in zip(KEYS, weights)}
        rows.append(dict(title=title, values=values, contributions=parts, score=round(sum(parts.values()), 2),
                         origin="catalog" if ref else "manual", stop=ref.get("stop"), peers=ref.get("members")))
    return dict(status="inferred", weights=dict(zip(KEYS, weights)),
                ranking=sorted(rows, key=lambda r: (-r["score"], r["title"])))


def market(data):
    if not isinstance(data, dict) or not all(isinstance(data.get(k), str) and data[k].strip()
                                            for k in ("scope", "source")) or not data["source"].startswith("https://"):
        raise ValueError("Expected market scope and HTTPS source")
    if any(type(data.get(k)) is not int or data[k] <= 0 for k in ("period", "units")):
        raise ValueError("Invalid year or establishment count")
    scenarios = data.get("assumptions")
    if not isinstance(scenarios, list) or not scenarios:
        raise ValueError("Provide scenarios")
    results = []
    for row in scenarios:
        keys = ("monthly_twd", "eligible_pct", "capture_pct", "capacity")
        if not isinstance(row, dict) or any(type(row.get(k)) is not int or row[k] < 0 for k in keys):
            raise ValueError("Expected nonnegative integer assumptions")
        price, eligible, capture, capacity = (row[k] for k in keys)
        if not price or max(eligible, capture) > 100:
            raise ValueError("Invalid price or percentage")
        tam = data["units"]
        sam = tam * eligible // 100
        som = min(capacity, sam * capture // 100)
        counts = dict(TAM=tam, SAM=sam, SOM=som)
        results.append(dict(accounts=counts, annual_twd={k: n*price*12 for k, n in counts.items()}))
    return dict(status="scenario_only", inputs=data, scenarios=results)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("titles", nargs="*")
    parser.add_argument("--weights", type=int, nargs=5, default=[1]*5, metavar=KEYS)
    parser.add_argument("--custom", type=Path)
    parser.add_argument("--market", type=Path)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--record", type=Path)
    mode.add_argument("--history", action="store_true")
    mode.add_argument("--feedback", action="store_true")
    args = parser.parse_args()
    try:
        from trials import adjust, history
        if args.record or args.history:
            if args.market or args.titles or args.custom:
                parser.error("Record or inspect trials separately")
            print(json.dumps(history(read(args.record)) if args.record else history(), ensure_ascii=False, indent=2))
            return
        if args.market and (args.titles or args.custom or args.feedback):
            parser.error("Use --market separately")
        result = market(read(args.market)) if args.market else matrix(args.titles, args.weights, read(args.custom) if args.custom else {})
        if args.feedback:
            adjust(result, history())
        print(json.dumps(result, ensure_ascii=False, indent=2))
    except (ValueError, OSError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
