#!/usr/bin/env python3
"""Read curated YC sources and the offline historical index. No network."""
import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def read(path):
    return json.loads(path.read_text(encoding="utf-8"))


def emit(value):
    print(json.dumps(value, ensure_ascii=True, indent=2))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("query", nargs="?", default="", help="Name, slug, or editorial tag")
    parser.add_argument("--batch", default="W27", help="Cohort code, e.g. W27, F26, SP26")
    parser.add_argument("--catalog", action="store_true", help="Include prior directory records")
    parser.add_argument("--list-batches", action="store_true", help="Return batch codes and counts")
    parser.add_argument("--classified", action="store_true", help="Attach existing classification or null")
    parser.add_argument("--role", choices=["application", "infrastructure", "other", "unknown", "unassessed"])
    args = parser.parse_args()
    catalog = ROOT / "data" / "catalog"
    if args.list_batches:
        emit(read(catalog / "index.json"))
        return
    code = args.batch.upper()
    if not code or not code.isascii() or not code.isalnum():
        parser.error("batch must be an ASCII alphanumeric code")
    curated_file = ROOT / "sources" / "yc" / code / "manifest.json"
    historical_file = catalog / f"{code}.json"
    curated = read(curated_file) if curated_file.exists() else None
    older = read(historical_file) if historical_file.exists() and (args.catalog or curated is None) else None
    supplements_file = catalog / "verified-supplements.json"
    supplements = read(supplements_file)["batches"].get(code) if supplements_file.exists() else None
    if curated is None and older is None and supplements is None:
        parser.error("batch not available; see --list-batches")
    rows = {}
    for dataset in (older, supplements, curated):
        if dataset is None:
            continue
        for item in dataset["sources"]:
            row = dict(item, evidence_status=dataset["coverage"], evidence_as_of=dataset["as_of"])
            rows[row["slug"]] = row
    q = args.query.casefold()
    matches = [
        row for row in sorted(rows.values(), key=lambda item: item["slug"])
        if q in " ".join([row["slug"], row["company"], *row.get("tags", [])]).casefold()
    ]
    if args.classified or args.role:
        path = ROOT / "data/classifications" / f"{code}.json"
        by_slug = {r["slug"]: r for r in read(path)} if path.is_file() else {}
        for row in matches:
            row["classification"] = by_slug.get(row["slug"])
        if args.role:
            matches = [r for r in matches if (r["classification"] or {}).get("agent_role", "unassessed") == args.role]
    emit({
        "schema_version": 1, "batch": code, "full_cohort": False,
        "indexed_scope": "dated directory and curated entries" if older else "individually reviewed entries only",
        "indexed_count": len(rows),
        "source_dates": {k: v["as_of"] for k, v in (("historical", older), ("supplements", supplements), ("curated", curated)) if v},
        "matches": matches,
    })


if __name__ == "__main__":
    main()
