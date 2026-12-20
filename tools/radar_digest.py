"""Summarize published radar evidence and Git changes, without contacting YC."""
import argparse
from collections import Counter
from datetime import date, datetime, timedelta, timezone
import json
from pathlib import Path
import subprocess

if __package__:
    from .research import DATA, ROOT, read, records
else:
    from research import DATA, ROOT, read, records


def days_since(start, end):
    seen = {}
    for path in sorted((DATA / "radar").glob("*.json"), reverse=True):
        for day in read(path)["days"]:
            d = date.fromisoformat(day["date"])
            if start <= d <= end:
                seen.setdefault(d, day)
    return seen


def git(*args):
    return subprocess.check_output(["git", *args], cwd=ROOT).decode("utf8")


def snapshot(ref):
    result = {}
    for folder in ("data/classifications", "data/catalog"):
        for path in git("ls-tree", "-r", "--name-only", ref, folder).splitlines():
            if not path.endswith(".json"):
                continue
            data = json.loads(git("show", f"{ref}:{path}"))
            if folder.endswith("classifications"):
                for r in data:
                    result[("判斷", r["batch"], r["slug"])] = tuple(r[k] for k in
                        ("agent_role", "borderline", "industry", "customer", "revenue_model", "training_supplier"))
            else:
                datasets = data["batches"] if path.endswith("verified-supplements.json") else {Path(path).stem: data}
                for code, batch in datasets.items():
                    for row in batch.get("sources", []):
                        result[("名單", code, row["slug"])] = (row.get("company"), row["source_url"])
    return result


def digest(start, end, previous=None, final="HEAD"):
    days = days_since(start, end)
    print(f"# YC 雷達 {start} 至 {end}\n")
    print(f"有紀錄 {len(days)} / {(end-start).days+1} 天。首次觀察日期不代表入選日期。缺資料不能推論零新增。")
    seen = set()
    for d, day in sorted(days.items(), reverse=True):
        print(f"\n## {d}\n\n{day['coverage']}\n")
        for item in day["items"]:
            key = item["type"], item["source_url"]
            if key in seen or key[0] not in ("launch", "first_seen"):
                continue
            seen.add(key)
            print(f"- {key[0]} [{item['name']}]({key[1]}) · {item['batch']} · {item['summary_zh']}")
    current = list(records())
    print("\n## 產業分類覆蓋（目前版本）\n")
    for sector, n in Counter(r["industry"] for r in current).most_common():
        print(f"- {sector or '未研究'} {n}/{len(current)}")
    print("\n## 索引及分類差分（編輯紀錄，非市場增減）\n")
    if not previous:
        print("缺少起始版本，無法判定差分。")
        return
    before, after = snapshot(previous), snapshot(final)
    old = Counter(v[2] for k, v in before.items() if k[0] == "判斷")
    new = Counter(v[2] for k, v in after.items() if k[0] == "判斷")
    for sector in sorted(old.keys() | new.keys(), key=str):
        print(f"- {sector or '未研究'} {old[sector]} → {new[sector]}")
    for kind in ("判斷", "名單"):
        keys = {k for k in before.keys() | after.keys() if k[0] == kind}
        print(f"- {kind} 新增 {len(keys-before.keys())}，移除 {len(keys-after.keys())}")
        for k in sorted(keys):
            if before.get(k) != after.get(k):
                print("  -", *k[1:], before.get(k, "—"), "→", after.get(k, "—"))
    print("\n名單名稱或網址變動、增刪配對均為待核對候選，未自動合併或刪除。")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--period", choices=("day", "week", "month"), default="day")
    parser.add_argument("--end", type=date.fromisoformat)
    args = parser.parse_args()
    today = datetime.now(timezone(timedelta(hours=8))).date()
    end = args.end or (today if args.period == "day" else today - timedelta(days=1))
    start = end.replace(day=1) if args.period == "month" else end - timedelta(days=6 if args.period == "week" else 0)
    previous = git("rev-list", "-1", "--before=" + start.isoformat() + "T00:00:00+08:00", "HEAD").strip()
    final = git("rev-list", "-1", "--before=" + end.isoformat() + "T23:59:59+08:00", "HEAD").strip()
    digest(start, end, previous, final or "HEAD")
