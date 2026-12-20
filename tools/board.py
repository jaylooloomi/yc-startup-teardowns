"""Private local idea board. Export format shared with the offline studio."""
import argparse
from datetime import datetime, timezone
import json
from pathlib import Path
import tempfile

STATES = ("active", "saved", "testing", "rejected")


def load(path):
    if not path.exists():
        return {}
    data = json.loads(path.read_text(encoding="utf-8-sig"))
    if data.get("version") != 1 or not isinstance(data.get("items"), dict):
        raise ValueError("Unsupported board format")
    for title, r in data["items"].items():
        if (not title.strip() or not isinstance(r, dict) or r.get("state") not in STATES
                or type(r.get("rating")) is not int or not 0 <= r["rating"] <= 5
                or not isinstance(r.get("note"), str)):
            raise ValueError("Invalid board entry")
    return data["items"]


def change(path, title, state=None, rating=None, note=None):
    items = load(path)
    if not title.strip() or (state is not None and state not in STATES):
        raise ValueError("Invalid title or state")
    r = items.setdefault(title, dict(state="active", rating=0, note=""))
    for k, value in (("rating", rating), ("state", state), ("note", note)):
        if value is not None:
            r[k] = value
    if type(r["rating"]) is not int or not 0 <= r["rating"] <= 5:
        raise ValueError("Rating must be 0–5")
    r["updated"] = datetime.now(timezone.utc).isoformat()
    path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile("w", dir=path.parent, delete=False, encoding="utf8") as f:
        json.dump(dict(version=1, items=items), f, ensure_ascii=False, indent=2)
    Path(f.name).replace(path)
    return r


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("action", choices=("list", "save", "test", "reject", "restore", "edit"))
    p.add_argument("title", nargs="?")
    p.add_argument("--file", type=Path, default=Path.home() / ".yc-teardowns/board.json")
    p.add_argument("--rating", type=int, choices=range(6))
    p.add_argument("--note")
    p.add_argument("--state", choices=STATES)
    a = p.parse_args()
    try:
        if a.action == "list":
            result = [dict(r, title=k) for k, r in load(a.file).items() if not a.state or r["state"] == a.state]
            result.sort(key=lambda r: (-r["rating"], r["title"]))
        else:
            if not a.title or a.state:
                p.error("provide a title; --state is only for list")
            state = dict(save="saved", test="testing", reject="rejected", restore="active").get(a.action)
            result = change(a.file, a.title, state, a.rating, a.note)
        print(json.dumps(result, ensure_ascii=False))
    except (ValueError, OSError) as exc:
        p.error(str(exc))


if __name__ == "__main__":
    main()
