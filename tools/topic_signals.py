"""Keep only matched terms from the authorized metadata input."""
import json
import sys
from pathlib import Path

from coverage_yc import metadata, ROOT
from opportunities import CONFIG, assign, read
from research import records


def extract(path):
    topics = read(CONFIG)["topics"]
    original = [t for t in topics if not t.get("match_source")]
    used = set()
    for row in records():
        topic, _, ease, _ = assign(row, original)
        if topic or ease == 1:
            used.add(row["slug"])
    hits = {}
    for _, slug, _, r in metadata(path):
        if slug in used or set(r["tags"]) & {"Hardware", "Robotics", "Biotech", "Hard Tech"}:
            continue
        text = " " + r["one_liner"].lower() + " "
        for t in topics:
            if t.get("match_source") != "yc-oss":
                continue
            word = next((w for w in t["keywords"].split("|") if w in text), None)
            if word:
                hits[slug] = [t["title"], word]
                break
    return hits


if __name__ == "__main__":
    path = ROOT / "sources/topic-signals.json"
    path.write_text(json.dumps(extract(Path(sys.argv[1])), ensure_ascii=False, indent=2) + "\n", encoding="utf8")
