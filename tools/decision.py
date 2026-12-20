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


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("titles", nargs="*")
    parser.add_argument("--weights", type=int, nargs=5, default=[1]*5, metavar=KEYS)
    parser.add_argument("--custom", type=Path)
    args = parser.parse_args()
    try:
        result = matrix(args.titles, args.weights, read(args.custom) if args.custom else {})
        print(json.dumps(result, ensure_ascii=False, indent=2))
    except (ValueError, OSError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
