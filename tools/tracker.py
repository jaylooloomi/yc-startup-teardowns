"""Diff current public evidence against the last distinct first-parent snapshot."""
import json
import subprocess

if __package__:
    from .research import ROOT, read
else:
    from research import ROOT, read

RANKING = "reports/opportunity-ranking.json"
LOCAL = "sources/taiwan/2026-12-20.json"


def snapshot(report, local):
    rows = {}
    for i, t in enumerate(report["topics"], 1):
        offers = {r["name"]: [r["price_twd"], r["terms"], r["feature"], r["relation"]]
                  for r in local["items"] if t["title"] in r["topics"]}
        rows[t["title"]] = dict(rank=i, score=t["score"], priced=t["priced"],
                                 members=sorted(t["members"]), offers=offers)
    return dict(version=report["version"], weights=report["weights"], rows=rows)


def compare(old, current):
    before, after = old["rows"], current["rows"]
    comparable = old["version"] == current["version"] and old["weights"] == current["weights"]
    for title in dict.fromkeys([*after, *before]):
        a, b = before.get(title), after.get(title)
        if a == b and comparable:
            continue
        status = "added" if a is None else "removed" if b is None else "changed"
        delta = {}
        if a and b and comparable:
            delta["rank_gain"] = a["rank"] - b["rank"]
            if None not in (a["score"], b["score"]):
                delta["score_change"] = round(b["score"] - a["score"], 2)
        yield dict(title=title, status=status, same_scoring_version=comparable,
                   before=a, after=b, **delta)


def git(*args):
    return subprocess.check_output(["git", *args], cwd=ROOT, stderr=subprocess.DEVNULL)


def track():
    current = snapshot(read(ROOT / RANKING), read(ROOT / LOCAL))
    try:
        revisions = git("log", "--first-parent", "--format=%H", "--", RANKING, LOCAL).decode().split()
        for sha in revisions:
            report = json.loads(git("show", sha + ":" + RANKING))
            local = json.loads(git("show", sha + ":" + LOCAL)) if git("ls-tree", sha, LOCAL) else {"items": []}
            previous = snapshot(report, local)
            if previous != current:
                return dict(baseline=sha, baseline_local=bool(local["items"]),
                            changes=list(compare(previous, current)))
    except (OSError, subprocess.CalledProcessError):
        pass
    return dict(baseline=None, baseline_local=False, changes=[], reason="no distinct history available")


if __name__ == "__main__":
    print(json.dumps(track(), ensure_ascii=False, indent=2))
