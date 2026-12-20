"""Compile a standalone static founder workbench from public data only."""
import json
import sys

from research import ROOT, read
from founder import plans
from brief import brief, markdown
from discovery import catalog, generate, sectors
from yc import topics


def build():
    profile = read(ROOT / "docs/founder-example.json")
    rows = plans(dict(profile, budget_twd=1000000, development_weeks=52))
    lookup = {r["title"]: r for r in topics(True, True)}
    search = {entry["title"]: terms for entry, terms, _, _ in catalog()[0]}
    concepts = read(ROOT / "data/concepts.json")
    patterns = read(ROOT / "data/idea-patterns.json")
    for r in rows:
        concept = concepts[r["title"]]
        r["concept"] = dict(concept, terms=search[r["title"]], operation=patterns[concept["pattern"]],
                            constraints=sectors()[concept["sector"]])
        r["ideas"] = [{k: item[k] for k in ("title", "mvp", "test", "stop")}
                      for item in generate(r["title"]) if item["seed"] == r["title"]]
        for item in [r, *r["ideas"]]:
            item["prd"] = markdown(brief(item["title"]))
        r["values"] = lookup[r["title"]]["values"]
    data = json.dumps(dict(profile=profile, rows=rows), ensure_ascii=False, separators=(",", ":"))
    template = (ROOT / "tools/studio.html").read_text(encoding="utf8")
    template = template.replace("/*BOARD*/", (ROOT / "tools/board.js").read_text(encoding="utf8"))
    return template.replace("/*PUBLIC*/", data.replace("<", r"\u003c"))


if __name__ == "__main__":
    path = ROOT / "docs/index.html"
    if "--check" in sys.argv:
        if path.read_text(encoding="utf8") != build():
            sys.exit("Run python tools/studio.py")
    else:
        path.write_text(build(), encoding="utf8")
