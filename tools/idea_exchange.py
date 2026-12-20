"""Versioned JSON exchange. Catalog content is always resolved from local data."""
import argparse
import hashlib
import json
from functools import lru_cache
from pathlib import Path

from discovery import inventory
from local_ai import FIELDS


@lru_cache(maxsize=1)
def titles():
    result = {}
    for row, _, title in inventory():
        result[row["title"]] = row["title"]
        result[title] = row["title"]
    return result


def identity(kind, parts):
    raw = json.dumps([kind, *parts], ensure_ascii=False, separators=(",", ":"))
    return "idea_" + hashlib.sha256(raw.encode()).hexdigest()[:32]


def normalize(row):
    if isinstance(row, str):
        row = dict(title=row)
    if not isinstance(row, dict) or not isinstance(row.get("title"), str):
        raise ValueError("Expected an idea title or object")
    title = row["title"]
    if "references" in row or row.get("idea_kind") == "ai":
        from brief import from_idea
        if "references" not in row and isinstance(row.get("source_topics"), list):
            row = dict(row, references=[dict(topic=t) for t in row["source_topics"]])
        b = from_idea(row)
        seeds = b["seeds"]
        if len(set(seeds)) != 2 or [r["topic"] for r in row["references"]] != seeds:
            raise ValueError("AI ideas require two distinct catalog topics")
        kind = "ai"
        parts = [row[k] for k in FIELDS] + seeds
    else:
        seed = titles().get(title)
        if not seed:
            raise ValueError(f"Unknown title: {title}. Supply the full invent JSON for AI ideas.")
        seeds = [seed]
        kind = "topic" if seed == title else "proposal"
        parts = [title]
        if "study" in row:
            from discovery import retrieve
            study = row["study"]
            if not isinstance(study, dict) or not isinstance(study.get("slug"), str):
                raise ValueError("Invalid study")
            match = retrieve(study["slug"])
            if not match or match[0].get("study") != study or study["topic"] != seed:
                raise ValueError("Incorrect study reference")
            parts.append(study["slug"])
        if row.get("seed", seed) != seed:
            raise ValueError("Incorrect seed")
    meta = dict(schema_version=1, idea_kind=kind, idea_id=identity(kind, parts),
                title=title, source_topics=seeds, status="proposed")
    for k, value in meta.items():
        if k in row and (row[k] != value or type(row[k]) is not type(value)):
            raise ValueError(f"Inconsistent {k} for {title}")
    return dict(row, **meta)


def load_items(path):
    obj = json.loads(path.read_text("utf-8-sig"))
    rows = obj.get("items", [obj]) if isinstance(obj, dict) else obj
    if not isinstance(rows, list) or not rows:
        raise ValueError("Expected a nonempty list or items envelope")
    return [normalize(r) for r in rows]


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("titles", nargs="*")
    parser.add_argument("--input", type=Path, action="append", default=[])
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    try:
        items = [normalize(t) for t in args.titles]
        for path in args.input:
            items.extend(load_items(path))
        if not items or len({r["idea_id"] for r in items}) != len(items):
            raise ValueError("Provide one or more distinct ideas")
        body = json.dumps(dict(items=items), ensure_ascii=False, indent=2)
        if args.output:
            with args.output.open("x", encoding="utf8") as stream:
                stream.write(body)
        else:
            print(body)
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
