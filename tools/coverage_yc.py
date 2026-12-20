"""Project a supplied YC-OSS export onto the reconciled local 2022–26 roster."""
import json
import re
import sys
from pathlib import Path

if __package__:
    from .research import ROOT, DATA, records, read, roster
else:
    from research import ROOT, DATA, records, read, roster

ALIASES = dict(zip("overlord reworkd certainly-health whip opslane edenhq sparkles agentmart".split(),
                   "forfeit docket-2 shoparoo-ai tensorfuse macbox jevonian taskhorse veriad".split()))
PATH = DATA / "coverage-2022-26.json"
DOMAINS = {
    "B2B": "horizontal", "Infrastructure": "software", "Security": "software",
    "Engineering, Product and Design": "software", "Finance and Accounting": "finance",
    "Supply Chain and Logistics": "logistics", "Retail": "commerce", "Legal": "legal",
    "Fintech": "finance", "Healthcare": "healthcare", "Education": "education",
    "Manufacturing and Robotics": "manufacturing", "Aviation and Space": "aerospace",
    "Defense": "defense", "Agriculture": "agriculture", "Energy": "energy",
    "Housing and Real Estate": "real_estate", "Construction": "construction",
    "Gaming": "media", "Content": "media", "Travel, Leisure and Tourism": "hospitality",
}


def infer(r):
    sub = r["subindustry"]
    group, detail = sub.split(" -> ")[0], sub.split(" -> ")[-1]
    tags = set(r["tags"])
    industry = DOMAINS.get(detail, DOMAINS.get(group, "unknown"))
    if industry in ("unknown", "horizontal"):
        hints = {DOMAINS[t] for t in tags if t in DOMAINS and t != "B2B"}
        if len(hints) == 1:
            industry = hints.pop()
    business = group == "B2B" or bool(tags & {"B2B", "Enterprise", "Enterprise Software"})
    consumer = group == "Consumer" or "Consumer" in tags
    buyer = ("unknown" if business and consumer else "business" if business else
             "consumer" if consumer else "unknown")
    signal = re.search(r"\b(?:for (?:ai )?agents|agent infrastructure|ai agents?|agentic)\b",
                       r["one_liner"].lower())
    word = signal[0] if signal else ""
    role = ("infrastructure" if word in ("for agents", "for ai agents", "agent infrastructure")
            else "application" if word and word != "agentic" else "unknown")
    basis = [sub, *sorted(tags & (set(DOMAINS) | {"Consumer", "Enterprise", "Enterprise Software"}))]
    if word:
        basis.append(word)
    return dict(industry=industry, customer=buyer, rationale="YC-OSS signals: " + ", ".join(basis),
                agent_role=role, borderline=bool(signal), revenue_model=None, training_supplier=None)


def metadata(path):
    export = {r["slug"]: r for r in read(path)}
    for b in read(DATA / "catalog/index.json")["batches"]:
        if not 2022 <= b["year"] <= 2026:
            continue
        for slug, source in roster(b["batch"]).items():
            if slug == "standard-gaussian":
                continue
            r = export[ALIASES.get(slug, slug)]
            if r["batch"] != b["name"]:
                raise ValueError(slug)
            yield b["batch"], slug, source, r


def commercial():
    for filename in ("2026-12-20.json", "extension.json"):
        archive = read(ROOT / "sources/commercial" / filename)
        for item in archive["items"]:
            yield dict(item, as_of=archive["as_of"])


def build(path):
    evidence = {r["slug"]: r for r in commercial()}
    sample = {r["slug"]: r for r in records()}
    for batch, slug, source, r in metadata(path):
        if slug in sample:
            yield dict(sample[slug], layer="sample", directory_slug=r["slug"])
        else:
            fields = infer(r)
            fields["revenue_model"] = evidence[slug]["revenue_model"]
            yield dict(schema_version=1, slug=slug, company=source["company"], batch=batch,
                       source_url=source["source_url"], directory_slug=r["slug"], layer="automatic",
                       as_of="2026-12-20", evidence_kind="inferred", report="reports/coverage.md", **fields)


def expanded():
    yield from read(PATH)
    yield from (r for r in records() if r["batch"] == "W27")


if __name__ == "__main__":
    rows = list(build(Path(sys.argv[1])))
    if len({r["slug"] for r in rows}) != 3189:
        raise ValueError("Unexpected roster size")
    PATH.write_text(json.dumps(rows, ensure_ascii=False, indent=2) + "\n", encoding="utf8")
