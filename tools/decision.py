"""Compare catalog titles or custom scorecards. All results are research hypotheses."""
import argparse
import json
from pathlib import Path

from research import ROOT, read

KEYS = ("ease", "payment", "space", "taiwan", "solo")


# Prototype design estimates, not observed development cost or demand.
DESIGNS = {
    "收件預檢": (5, 5, ("補件",), "單表欄位規則"),
    "例外工作台": (3, 4, ("分流", "排程"), "例外排序與人工處理佇列"),
    "交班回條": (4, 3, ("交接", "簽核"), "跨角色確認與撤銷"),
    "異動訂閱": (2, 2, ("比對", "追蹤"), "保存版本並追蹤影響對象"),
    "新人演練": (3, 3, (), "需準備匿名教材及標準答案"),
}


def matrix(titles, weights, custom, items=()):
    from idea_exchange import identity, normalize, titles as known
    if len(weights) != len(KEYS) or min(weights) < 0 or not sum(weights):
        raise ValueError("Expected five nonnegative weights with positive sum")
    catalog = {r["title"]: r for r in read(ROOT / "reports/opportunity-ranking.json")["topics"]}
    if not isinstance(custom, dict) or catalog.keys() & custom.keys():
        raise ValueError("Use distinct custom titles or override by idea_id")
    candidates = [normalize(r) for r in items]
    for title in titles:
        if title in custom and title not in known() and title.strip():
            candidates.append(dict(title=title, idea_id=identity("manual", [title]),
                                   idea_kind="manual", source_topics=[]))
        else:
            candidates.append(normalize(title))
    if len(candidates) < 2 or len({r["idea_id"] for r in candidates}) != len(candidates):
        raise ValueError("Choose at least two distinct ideas")
    concepts = read(ROOT / "data/concepts.json")
    rows = []
    for item in candidates:
        title, uid, kind = (item[k] for k in ("title", "idea_id", "idea_kind"))
        sources = [catalog[t] for t in item["source_topics"]]
        override = uid if uid in custom else title if title in custom and kind != "ai" else None
        if override:
            values = custom[override]
            if not isinstance(values, dict) or set(values) != set(KEYS) or any(
                    type(v) not in (int, float) or not 1 <= v <= 5 for v in values.values()):
                raise ValueError(f"Expected five 1–5 scores for {title}")
            origin = "manual"
        else:
            origin = dict(topic="catalog", proposal="inherited", ai="source_mean")[kind]
            values = {}
            for k in KEYS:
                samples = [s["values"][k] for s in sources]
                values[k] = None if None in samples else sum(samples) / len(samples)
        design = None
        if kind == "proposal" and not override:
            angle = title.rsplit("・", 1)[1]
            ease, solo, patterns, reason = DESIGNS[angle]
            pattern = concepts[sources[0]["title"]]["pattern"]
            fit = pattern in patterns
            design = dict(angle=angle, rationale=reason, workflow=pattern, fit=fit,
                          ease=ease, solo=solo, parent_values=values.copy())
            for key, estimate in (("ease", ease), ("solo", solo)):
                values[key] = (values[key] + (min(5, estimate + 2) if fit else max(1, estimate - 1))) / 2
            origin = "proposal_estimate"
        used = sum(w for k, w in zip(KEYS, weights) if values[k] is not None)
        parts = {k: values[k] * 20 * w / used if used and values[k] is not None else None
                 for k, w in zip(KEYS, weights)}
        ref = sources[0] if len(sources) == 1 else {}
        rows.append(dict(title=title, idea_id=uid, idea_kind=kind, source_topics=item["source_topics"],
                         values=values, contributions=parts, origin=origin, design=design,
                         coverage_pct=round(100 * used / sum(weights), 2),
                         missing=[k for k in KEYS if values[k] is None],
                         score=round(sum(v for v in parts.values() if v is not None), 2) if used else None,
                         stop=item.get("stop", ref.get("stop")), peers=sorted({p for s in sources for p in s["members"]})))
    return dict(status="inferred", weights=dict(zip(KEYS, weights)),
                warning="Proposal feasibility is estimated. Market dimensions and AI source means are proxies. Missing metrics are excluded and weights rescaled.",
                ranking=sorted(rows, key=lambda r: (r["score"] is None, -(r["score"] or 0), r["title"], r["idea_id"])))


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
    parser.add_argument("--ideas", type=Path, action="append", default=[])
    parser.add_argument("--market", type=Path)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--record", type=Path)
    mode.add_argument("--history", action="store_true")
    mode.add_argument("--feedback", action="store_true")
    args = parser.parse_args()
    try:
        from trials import adjust, history
        if args.record or args.history:
            if args.market or args.titles or args.ideas or args.custom:
                parser.error("Record or inspect trials separately")
            print(json.dumps(history(read(args.record)) if args.record else history(), ensure_ascii=False, indent=2))
            return
        if args.market and (args.titles or args.ideas or args.custom or args.feedback):
            parser.error("Use --market separately")
        from idea_exchange import load_items
        items = [r for path in args.ideas for r in load_items(path)]
        result = market(read(args.market)) if args.market else matrix(
            args.titles, args.weights, read(args.custom) if args.custom else {}, items)
        if args.feedback:
            adjust(result, history())
        print(json.dumps(result, ensure_ascii=False, indent=2))
    except (ValueError, OSError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
