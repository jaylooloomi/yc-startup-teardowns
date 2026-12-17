#!/usr/bin/env python3
"""Find links in this repository's curated source index. No network access."""
import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("query", nargs="?", default="", help="Name, slug, or tag")
    parser.add_argument("--batch", default="W27", help="Batch code, e.g. W27")
    args = parser.parse_args()
    code = args.batch.upper()
    if not code or not code.isascii() or not code.isalnum():
        parser.error("batch must be an ASCII alphanumeric code")
    path = ROOT / "sources" / "yc" / code / "manifest.json"
    if not path.is_file():
        parser.error("batch not available")
    manifest = json.loads(path.read_text(encoding="utf-8"))
    q = args.query.casefold()
    matches = [
        row for row in manifest["sources"]
        if q in " ".join([row["slug"], row["company"], *row.get("tags", [])]).casefold()
    ]
    print(json.dumps({
        "batch": code,
        "as_of": manifest["as_of"],
        "coverage": manifest["coverage"],
        "full_cohort": manifest["full_cohort"],
        "matches": matches,
    }, ensure_ascii=True, indent=2))

if __name__ == "__main__":
    main()
