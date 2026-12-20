"""Run identical factual retrieval tasks or grade independent structured answers."""
import argparse
import asyncio
import json
import os
import subprocess
import sys
from pathlib import Path

if __package__:
    from .research import ROOT, read
else:
    from research import ROOT, read

CASES = read(ROOT / "data/research-benchmark.json")


def grade(answers):
    if not isinstance(answers, dict):
        raise ValueError("expected an object keyed by task id")
    failures = {}
    counts = dict(value=0, source=0, as_of=0)
    for case in CASES:
        answer = answers.get(case["id"], {})
        wrong = []
        for key in counts:
            if (isinstance(answer, dict) and key in answer
                    and type(answer[key]) is type(case[key]) and answer[key] == case[key]):
                counts[key] += 1
            else:
                wrong.append(key)
        if wrong:
            failures[case["id"]] = wrong
    n = len(CASES)
    return dict(total=n, passed=n-len(failures), success_pct=round(100*(n-len(failures))/n, 2),
                correct=counts, failures=failures)


def extract(case, row):
    return dict(value=row[case["field"]], source=row.get("source_url", row.get("source")), as_of=row["as_of"])


def select_result(case, rows):
    exact = [r for r in rows if r.get("name", r.get("slug")) == case["query"]]
    matches = exact or rows
    if len(matches) != 1:
        raise ValueError(f"Expected one result for {case['id']}, got {len(matches)}")
    return extract(case, matches[0])


def cli_answers():
    answers = {}
    for c in CASES:
        raw = subprocess.check_output([sys.executable, "tools/yc.py", c["kind"], c["query"]], cwd=ROOT)
        answers[c["id"]] = select_result(c, json.loads(raw)["items"])
    return answers


async def mcp_answers():
    from mcp import ClientSession, StdioServerParameters
    from mcp.client.stdio import stdio_client
    params = StdioServerParameters(command=sys.executable, args=[str(ROOT / "tools/yc_mcp.py")],
                                   env={"PYTHONPATH": os.environ.get("PYTHONPATH", "")})
    answers = {}
    async with stdio_client(params) as streams, ClientSession(*streams) as client:
        await client.initialize()
        for c in CASES:
            tw = c["kind"] == "taiwan"
            result = await client.call_tool("taiwan_competitors" if tw else "get_company",
                                            {"query" if tw else "slug": c["query"]})
            if result.isError:
                raise RuntimeError(c["id"])
            answers[c["id"]] = select_result(c, [json.loads(row.text) for row in result.content])
    return answers


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--tasks", action="store_true")
    parser.add_argument("--mcp", action="store_true")
    parser.add_argument("--answers", nargs="+", type=Path)
    args = parser.parse_args()
    if args.tasks:
        print(json.dumps([{k: c[k] for k in ("id", "kind", "query", "field")} for c in CASES]))
        sys.exit()
    results = ({str(p): grade(read(p)) for p in args.answers} if args.answers
               else {"cli": grade(cli_answers())})
    if args.mcp:
        results["mcp"] = grade(asyncio.run(mcp_answers()))
    print(json.dumps(results, indent=2))
    sys.exit(int(any(r["failures"] for r in results.values())))
