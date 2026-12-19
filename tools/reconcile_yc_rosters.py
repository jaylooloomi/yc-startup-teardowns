#!/usr/bin/env python3
"""Compare a frozen YC catalogue against supplied, permitted roster evidence offline."""
import argparse
from collections import defaultdict
from datetime import date
import json
from pathlib import Path
import re
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
BATCH = re.compile(r"[A-Z]{1,3}[0-9]{2}\Z")
SLUG = re.compile(r"[a-z0-9]+(?:[-_][a-z0-9]+)*\Z")


def read(path):
    return json.loads(path.read_text(encoding="utf-8"))


def official(url):
    u = urlsplit(url)
    if (u.scheme != "https" or u.netloc not in ("www.ycombinator.com", "ycombinator.com")
            or not (u.path == "/companies" or u.path.startswith("/companies/"))
            or u.fragment):
        raise ValueError("not an official YC company directory URL")
    return u


def rows(items, aliases, verify=False):
    output = {}
    for item in items:
        raw = item["slug"]
        slug = aliases.get(raw, raw)
        name = item["company"].strip()
        url = item["source_url"]
        if not SLUG.fullmatch(raw) or not name:
            raise ValueError("invalid slug or missing company name")
        if verify:
            u = official(url)
            if u.path.rstrip("/") != "/companies/" + raw or u.query:
                raise ValueError("profile source does not match slug: " + raw)
        row = {"slug": slug, "company": name, "source_url": url}
        if slug in output and row != output[slug]:
            raise ValueError("conflicting rows for canonical slug: " + slug)
        output[slug] = row
    return output


def compare(root, evidence, start=2020, end=2027):
    if evidence["schema_version"] != 1 or not 2000 <= start <= end <= 2099:
        raise ValueError("unsupported schema or year range")
    cat = root / "data" / "catalog"
    index = read(cat / "index.json")
    supp = read(cat / "verified-supplements.json")["batches"]
    aliases = evidence.get("aliases", {})
    for old, new in aliases.items():
        if not SLUG.fullmatch(old) or not SLUG.fullmatch(new) or new in aliases:
            raise ValueError("aliases must map directly to a canonical slug")
    manifests = evidence["batches"]
    for code in manifests:
        if not BATCH.fullmatch(code):
            raise ValueError("invalid batch code: " + code)
    older, current, locations, snapshots = {}, {}, defaultdict(set), {}
    known = set()
    for entry in index["batches"]:
        code = entry["batch"]
        if not BATCH.fullmatch(code) or entry["path"] != code + ".json":
            continue  # non-cohort metadata (e.g. unassigned)
        known.add(code)
        data = read(cat / (code + ".json"))
        if data["batch"] != code or len(data["sources"]) != entry["count"]:
            raise ValueError("inconsistent frozen catalogue: " + code)
        snapshots[code] = data["as_of"]
        older[code] = rows(data["sources"], aliases)
    in_scope = {c for c in known | set(manifests) if start <= 2000 + int(c[-2:]) <= end}
    curated_codes = {p.parent.name for p in (root / "sources" / "yc").glob("*/manifest.json")
                     if BATCH.fullmatch(p.parent.name)}
    # The year range filters reports, not identities already present in the catalogue.
    supplement_codes = {code for code in supp if BATCH.fullmatch(code)}
    for code in known | supplement_codes | curated_codes | in_scope:
        curated = root / "sources" / "yc" / code / "manifest.json"
        layers = [older.get(code, {}), rows(supp.get(code, {}).get("sources", []), aliases)]
        if curated.is_file():
            layers.append(rows(read(curated)["sources"], aliases))
        current[code] = {slug: row for layer in layers for slug, row in layer.items()}
        for slug in current[code]:
            locations[slug].add(code)
    supplied = {}
    incoming = defaultdict(set)
    for code in in_scope & manifests.keys():
        batch = manifests[code]
        directory = official(batch["source_url"])
        date.fromisoformat(batch["checked_on"])
        members = rows(batch["sources"], aliases, verify=True)
        expected = batch.get("expected_count")
        complete = batch.get("complete") is True
        if complete and (type(expected) is not int or expected != len(members)
                         or expected < 1 or len(batch["sources"]) != expected
                         or directory.path.rstrip("/") != "/companies"):
            raise ValueError("complete roster requires matching unique count and directory evidence: " + code)
        supplied[code] = members
        for slug in members:
            incoming[slug].add(code)
    rank = {"W": 0, "F": 1, "S": 2, "SP": 3}
    result = []
    for code in sorted(in_scope, key=lambda c: (-int(c[-2:]), rank.get(c[:-2], 4), c)):
        report = {"batch": code, "snapshot_as_of": snapshots.get(code),
                  "snapshot_count": len(older.get(code, {})), "searchable_count": len(current[code])}
        if code not in supplied:
            result.append(dict(report, status="not_checked"))
            continue
        batch, members = manifests[code], supplied[code]
        existing = current[code]
        new, moves, conflicts = [], [], []
        for slug in sorted(members):
            others = locations[slug] - {code}
            if len(incoming[slug]) > 1 or len(locations[slug]) > 1:
                conflicts.append({"slug": slug, "indexed_batches": sorted(locations[slug]),
                                  "observed_batches": sorted(incoming[slug])})
            elif others:
                moves.append({"slug": slug, "from": sorted(others), "to": code})
            elif slug not in existing:
                new.append(members[slug])
        complete = batch.get("complete") is True
        result.append(dict(report, status="enumerated" if complete else "partial",
                           source_url=batch["source_url"], checked_on=batch["checked_on"],
                           observed_count=len(members), expected_count=batch.get("expected_count"),
                           matched_count=len(members.keys() & existing.keys()),
                           verified_addition_candidates=new, possible_moves=moves, conflicts=conflicts,
                           not_seen=sorted(existing.keys() - members.keys()) if complete else None))
    return {"schema_version": 1, "scope_years": [start, end], "snapshot_as_of": index["as_of"],
            "scope_note": "Only batches known to the frozen catalogue or supplied evidence; no files modified.",
            "batches": result}


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--evidence", type=Path, required=True)
    cli.add_argument("--root", type=Path, default=ROOT)
    cli.add_argument("--from-year", type=int, default=2020)
    cli.add_argument("--to-year", type=int, default=2027)
    args = cli.parse_args()
    try:
        result = compare(args.root, read(args.evidence), args.from_year, args.to_year)
    except (OSError, ValueError, KeyError, TypeError, AttributeError) as exc:
        cli.error(str(exc))
    print(json.dumps(result, ensure_ascii=True, indent=2))


if __name__ == "__main__":
    main()
