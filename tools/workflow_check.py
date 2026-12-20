"""End-to-end acceptance for every published study, independent of factual lookup scores."""
import json
from research import DATA, read
from startup import startup


def check():
    rows = []
    for study in read(DATA / "index.json"):
        slug = study["slug"]
        try:
            report = startup(slug, full=True)
            items = report["items"]
            ok = (len(items) >= 2 and report["selected_id"] == items[0]["idea_id"]
                  and all(any(e["slug"] == slug for e in i["examples"]) for i in items)
                  and report["research"] and report["prd"]["test"] and report["prd"]["stop"]
                  and report["prd"]["title"] in report["markdown"] and report["status"] == "proposed")
            rows.append(dict(slug=slug, passed=bool(ok), ties=report["tied_for_first"]))
        except ValueError as exc:
            rows.append(dict(slug=slug, passed=False, reason=str(exc)))
    return dict(total=len(rows), passed=sum(r["passed"] for r in rows), cases=rows)


if __name__ == "__main__":
    import argparse
    argparse.ArgumentParser(description=__doc__).parse_args()
    result = check()
    print(json.dumps(result, ensure_ascii=False))
    raise SystemExit(int(not result["total"] or result["passed"] != result["total"]))
