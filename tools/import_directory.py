#!/usr/bin/env python3
"""Build offline per-cohort fact indexes from a locally supplied CSV."""
import argparse
import csv
import json
import re
from collections import defaultdict
from pathlib import Path

BATCH = {"Winter": "W", "Spring": "SP", "Summer": "S", "Fall": "F"}
ORDER = {"Winter": 3, "Fall": 2, "Summer": 1, "Spring": 0}
SLUG = re.compile(r"[a-z0-9][a-z0-9_-]*")

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_file", type=Path)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--expected-count", type=int, required=True)
    parser.add_argument("--snapshot-date", required=True)
    args = parser.parse_args()
    if args.output.exists():
        parser.error("output directory already exists")
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", args.snapshot_date):
        parser.error("snapshot date must use YYYY-MM-DD")
    grouped, unknown, seen = defaultdict(list), [], set()
    with args.csv_file.open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream)
        if not reader.fieldnames:
            parser.error("empty CSV header")
        reader.fieldnames = [name.lstrip("\ufeff").strip() for name in reader.fieldnames]
        if not {"slug", "name", "batch", "url"}.issubset(reader.fieldnames):
            parser.error("missing required CSV columns")
        for row in reader:
            slug, name, batch = (row[k].strip() for k in ("slug", "name", "batch"))
            url = row["url"].strip()
            if (not SLUG.fullmatch(slug) or not name or slug in seen
                or url != f"https://www.ycombinator.com/companies/{slug}"):
                parser.error(f"invalid or duplicate factual record: {slug!r}")
            seen.add(slug)
            item = {"slug": slug, "company": name, "source_url": url}
            found = re.fullmatch(r"(Winter|Spring|Summer|Fall) (20\d{2})", batch)
            if not found:
                unknown.append(item)
                continue
            season, year = found.groups()
            grouped[(int(year), season)].append(item)
    if len(seen) != args.expected_count:
        parser.error(f"expected {args.expected_count}, got {len(seen)}")
    args.output.mkdir(parents=True, exist_ok=False)
    out = args.output
    cohorts = []
    for (year, season), rows in sorted(grouped.items(), key=lambda v: (v[0][0], ORDER[v[0][1]]), reverse=True):
        code = f"{BATCH[season]}{str(year)[-2:]}"
        rows.sort(key=lambda r: r["slug"])
        filename = code + ".json"
        write(out / filename, {"schema_version": 1, "batch": code, "official_batch_name": f"{season} {year}",
                              "as_of": args.snapshot_date, "coverage": "prior-directory-index",
                              "count": len(rows), "sources": rows})
        cohorts.append({"batch": code, "name": f"{season} {year}", "year": year,
                        "count": len(rows), "path": filename})
    if unknown:
        write(out / "unassigned.json", {"as_of": args.snapshot_date, "sources": sorted(unknown, key=lambda row: row["slug"])})
    summary = {"schema_version": 1, "as_of": args.snapshot_date,
               "scope": "previously indexed public YC directory records; not asserted complete or current",
               "total": len(seen), "unassigned": len(unknown), "batches": cohorts}
    write(out / "index.json", summary)
    print(json.dumps({"total": len(seen), "unassigned": len(unknown), "batch_count": len(cohorts),
                      "earliest": min(y for y, _ in grouped), "latest": max(y for y, _ in grouped),
                      "recent": [x for x in cohorts if x["year"] >= 2026]}, ensure_ascii=True))

def write(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

if __name__ == "__main__":
    main()



