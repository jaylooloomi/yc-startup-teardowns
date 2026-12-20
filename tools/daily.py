"""Generate a dated, local research shortlist without scheduling or publishing."""
import argparse
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

from discovery import ANGLES, catalog, challenge, proposal


def daily(day="today"):
    target = (datetime.now(timezone(timedelta(hours=8))).date() if day == "today"
              else date.fromisoformat(day))
    rows = sorted(catalog()[0], key=lambda entry: entry[0]["title"])
    # Coprime stride for the 100-topic catalog. Rotate angles each full traversal.
    offset = (target - date(2026, 12, 20)).days * 3
    result = []
    for i in range(3):
        cycle, index = divmod(offset + i, len(rows))
        row, _, _, refs = rows[index * 37 % len(rows)]
        context = dict(row, examples=[dict(slug=c["slug"], url=c["source"]) for c in refs[:3]])
        item = proposal(context, ANGLES[(cycle + index) % len(ANGLES)])
        case = challenge(row)
        result.append(dict(day=target.isoformat(), **item, demand=case["demand"],
                           overlap=case["overlap"], counterargument=case["risks"][1]))
    return result


def markdown(rows):
    lines = [f"# 每日創業靈感 · {rows[0]['day']}", "",
             "從既有研究輪選三個提案。日期是選題日，來源日期另列。所有測試均待執行。"]
    for r in rows:
        links = [f"[{s['slug']}]({s['url']})" for s in r["examples"]]
        signals = [f"[{s['forum']} · {s['date']}]({s['url']})" for s in r["demand"]["signals"]]
        lines.extend(["", f"## {r['title']}（{r['sector']}）", "",
                      f"**痛點假設**　{r['user']}可能遇到「{r['hypothesis']}」。",
                      "", r["mvp"], "", r["interview"], "", r["test"] + r["stop"],
                      "", r["counterargument"]["concern"] + "。" + r["counterargument"]["reject_if"],
                      "", f"YC 參考案例（{r['as_of']}）　" + "、".join(links),
                      "", "相關討論（不代表付費意願）　" + ("、".join(signals) or "尚未收錄")])
    return "\n".join(lines) + "\n"


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--date", default="today")
    p.add_argument("--output", type=Path)
    args = p.parse_args()
    try:
        report = markdown(daily(args.date))
        if args.output:
            args.output.parent.mkdir(parents=True, exist_ok=True)
            args.output.write_text(report, encoding="utf8")
        else:
            print(report, end="")
    except (ValueError, OSError) as exc:
        p.error(str(exc))
