#!/usr/bin/env python3
"""Check that the teardown index, source manifests, and catalog agree. No network access."""
import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
STATUSES = {"proposed", "passed", "failed", "inconclusive"}


def load(path, errors):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        errors.append(f"{path.as_posix()}: cannot read JSON ({exc.__class__.__name__})")
        return None


def check_manifests(root, errors):
    manifests = {}
    for path in sorted((root / "sources" / "yc").glob("*/manifest.json")):
        rel = path.relative_to(root).as_posix()
        data = load(path, errors)
        if data is None:
            continue
        cohort = data.get("cohort")
        if cohort != path.parent.name:
            errors.append(f"{rel}: cohort {cohort!r} does not match directory")
        sources = data.get("sources", [])
        if data.get("reviewed_count") != len(sources):
            errors.append(f"{rel}: reviewed_count {data.get('reviewed_count')} != {len(sources)} sources")
        slugs = {}
        for row in sources:
            slug = row.get("slug")
            if slug in slugs:
                errors.append(f"{rel}: duplicate slug {slug!r}")
            slugs[slug] = row
            if row.get("batch") != cohort:
                errors.append(f"{rel}: {slug!r} batch {row.get('batch')!r} != {cohort!r}")
            artifact = row.get("artifact")
            if artifact and not (root / artifact).is_file():
                errors.append(f"{rel}: {slug!r} artifact {artifact} not found")
        manifests[path.parent.name] = slugs
    return manifests


def check_catalog(root, errors):
    base = root / "data" / "catalog"
    index = load(base / "index.json", errors) if (base / "index.json").is_file() else None
    catalog = {}
    if index is None:
        return catalog
    seen, total = set(), 0
    for entry in index.get("batches", []):
        code, path = entry.get("batch"), base / entry.get("path", "")
        data = load(path, errors) if path.is_file() else None
        if data is None:
            if not path.is_file():
                errors.append(f"data/catalog/index.json: {code} file {entry.get('path')} not found")
            continue
        rows = data.get("sources", [])
        if not (entry.get("count") == data.get("count") == len(rows)):
            errors.append(f"data/catalog/{entry.get('path')}: count mismatch with index or rows")
        for row in rows:
            if row["slug"] in seen:
                errors.append(f"data/catalog: slug {row['slug']!r} appears in more than one batch")
            seen.add(row["slug"])
        total += len(rows)
        catalog[code] = {row["slug"] for row in rows}
    if total + index.get("unassigned", 0) != index.get("total"):
        errors.append("data/catalog/index.json: total != sum of batch counts + unassigned")
    supplements = base / "verified-supplements.json"
    data = load(supplements, errors) if supplements.is_file() else None
    for code, batch in (data or {}).get("batches", {}).items():
        catalog.setdefault(code, set()).update(row["slug"] for row in batch.get("sources", []))
    return catalog


def check_index(root, manifests, catalog, errors):
    index = load(root / "data" / "index.json", errors)
    if index is None:
        return
    seen = set()
    for item in index:
        slug, batch, teardown = item.get("slug"), item.get("batch"), item.get("teardown", "")
        where = f"data/index.json: {slug!r}"
        if slug in seen:
            errors.append(f"{where} listed twice")
        seen.add(slug)
        if item.get("experiment_status") not in STATUSES:
            errors.append(f"{where} has invalid experiment_status {item.get('experiment_status')!r}")
        if not (root / teardown).is_file():
            errors.append(f"{where} teardown {teardown} not found")
        # The reviewed manifest is a separate, partial set; only entries present in it must agree.
        source = manifests.get(batch, {}).get(slug)
        if source is not None and source.get("artifact") != teardown:
            errors.append(f"{where} manifest artifact {source.get('artifact')!r} != {teardown!r}")
        # Known companies = frozen snapshot + verified supplements + reviewed manifest (as in find_source.py).
        if catalog and source is None and slug not in catalog.get(batch, set()):
            errors.append(f"{where} not found in data/catalog/{batch}.json, supplements, or manifest")


def check(root=ROOT):
    root = Path(root)
    errors = []
    manifests = check_manifests(root, errors)
    catalog = check_catalog(root, errors)
    check_index(root, manifests, catalog, errors)
    return errors


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=ROOT)
    args = parser.parse_args(argv)
    errors = check(args.root)
    for error in errors:
        print(error, file=sys.stderr)
    print(json.dumps({"ok": not errors, "errors": len(errors)}))
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
