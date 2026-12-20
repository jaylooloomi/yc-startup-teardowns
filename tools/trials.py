"""Register trials and record one observation per trial, locally."""
import json
import math
import sqlite3
from contextlib import closing
from datetime import datetime, timezone

from research import ROOT

DB = ROOT / "experiments/local/trials.sqlite"


def validate(event):
    if not isinstance(event, dict):
        raise ValueError("Expected an event object")
    plan = event.get("kind") == "plan"
    texts = ("id title hypothesis baseline conditions metric guardrail reference".split()
             if plan else ["id", "evidence"])
    if any(not isinstance(event.get(k), str) or not event[k].strip() for k in texts):
        raise ValueError("Required text fields: " + ", ".join(texts))
    count = event.get("minimum" if plan else "n")
    value = event.get("target" if plan else "observed")
    if type(count) is not int or count < 1 or type(value) not in (int, float) or not math.isfinite(value):
        raise ValueError("Expected a positive sample count and finite metric")
    if plan:
        if event.get("direction") not in ("gte", "lte"):
            raise ValueError("Use gte or lte")
    elif event.get("kind") != "result" or type(event.get("safe")) is not bool:
        raise ValueError("Expected a result and boolean safe")


def outcome(p, r):
    if not r:
        return "proposed"
    if not r["safe"]:
        return "failed"
    if r["n"] < p["minimum"]:
        return "inconclusive"
    success = (r["observed"] >= p["target"] if p["direction"] == "gte"
               else r["observed"] <= p["target"])
    return "passed" if success else "failed"


def history(event=None, path=DB):
    if event is None and not path.exists():
        return []
    path.parent.mkdir(exist_ok=True, parents=True)
    with closing(sqlite3.connect(path)) as db, db:
        db.execute("CREATE TABLE IF NOT EXISTS events (id TEXT, kind TEXT, body TEXT, PRIMARY KEY(id,kind))")
        if event is not None:
            validate(event)
            uid = event["id"]
            if event["kind"] == "result" and not db.execute(
                    "SELECT 1 FROM events WHERE id=? AND kind='plan'", (uid,)).fetchone():
                raise ValueError("Register a plan first")
            payload = dict(event, logged_at=datetime.now(timezone.utc).isoformat())
            try:
                db.execute("INSERT INTO events VALUES (?,?,?)", (uid, event["kind"], json.dumps(payload)))
            except sqlite3.IntegrityError as exc:
                raise ValueError("Already recorded. Use a new trial id for reruns.") from exc
        groups = {}
        for uid, kind, body in db.execute("SELECT * FROM events ORDER BY rowid"):
            groups.setdefault(uid, {})[kind] = json.loads(body)
        return [dict(**g, status=outcome(g["plan"], g.get("result"))) for g in groups.values()]


def adjust(result, trials):
    for row in result["ranking"]:
        if row["score"] is None:
            row.update(base_score=None, trials={})
            continue
        outcomes = {t["plan"]["id"]: t["status"] for t in trials
                    if (t["plan"]["idea_id"] == row.get("idea_id") if "idea_id" in t["plan"]
                        else row.get("idea_kind") != "ai" and t["plan"]["title"] == row["title"])}
        delta = sum({"passed": 5, "failed": -5}.get(v, 0) for v in outcomes.values())
        score = min(100, max(0, row["score"] + min(10, max(-10, delta))))
        row.update(base_score=row["score"], trials=outcomes, score=round(score, 2))
    result["ranking"].sort(key=lambda r: (r["score"] is None, -(r["score"] or 0), r["title"]))
    return result
