"""Compile a proposed product brief, scope and ordered acceptance tasks."""
import argparse
from functools import lru_cache
from pathlib import Path

from discovery import ANGLES, canonical, catalog, demand_for, proposal, sectors
from research import DATA, read


@lru_cache(maxsize=1)
def mapping():
    out = {}
    for row, _, _, refs in catalog()[0]:
        entry = dict(row, examples=[dict(slug=c["slug"], url=c["source"]) for c in refs[:3]])
        out[canonical(row["title"])] = (entry, None)
        for angle in ANGLES:
            out[canonical(row["subject"] + "・" + angle[0])] = (entry, angle)
    return out


@lru_cache(maxsize=1)
def workflows():
    return {r["title"]: r for r in read(DATA / "opportunity-rules.json")["topics"]}


def brief(title):
    match = mapping().get(canonical(title))
    if not match:
        raise ValueError("請使用完整題名或提案名稱。可用 yc.py ideas 搜尋。")
    row, angle = match
    seed = row["title"]
    config = workflows()[seed]
    sector = sectors()[row["sector"]]
    action, output, hazard = read(DATA / "idea-patterns.json")[row["pattern"]]
    idea = proposal(row, angle or ANGLES[0])
    user = row["user"]
    goal = idea["mvp"] if angle else config["task"] + "。" + action
    target = angle[2] if angle else "檢視並匯出" + output
    test = idea["test"] if angle else (
        "7 天內找 3 人各用 10 筆合成案例交替測試。至少 2 人的耗時中位數降低 25%，"
        "且正確率不降。樣本不足或基準為零時保留未定。")
    tasks = []

    def task(name, acceptance):
        n = len(tasks)
        tasks.append(dict(id=f"T{n+1}", depends_on=[f"T{n}"] if n else [],
                          work=name, acceptance=acceptance))

    task("建立" + row["subject"] + "的匿名測試資料", "10 筆合成案例包含正常、缺值、重複及例外，各有預期答案。")
    task("匯入並驗證" + sector["key"], "缺少識別碼時標記待確認，重複匯入不覆寫或新增重複紀錄。")
    task("實作" + row["pattern"] + "邏輯", action + "。測試結果可回溯至原始列及規則。")
    task("製作" + (angle[0] if angle else output), target + "。未確認項目維持待處理，修改可撤銷。")
    task("加入人工複核與匯出", "匯出檔僅含已確認列及確認時間。驗證「" + hazard + "」時阻擋匯出。")
    task("記錄驗證指標", "依參與者分別保存基準與原型的" + (angle[3] if angle else "完成時間") +
         "及正確率。樣本不足不顯示通過。")
    return dict(title=idea["title"] if angle else seed, seed=seed, status="proposed",
                user=user, buyer=idea["buyer_hypothesis"], hypothesis=row["pain"],
                baseline=config["baseline"], mvp=goal, input=sector["key"] + "、" + row["subject"],
                output=target, constraint=sector["guard"],
                excluded=["正式系統串接", "未經確認的對外寫入", "自動收費"],
                tasks=tasks, interview=idea["interview"], test=test,
                stop=idea["stop"] if angle else "發生「" + config["stop"] + "」立即停測。",
                examples=idea["examples"], alternatives=idea["alternatives"],
                discussions=demand_for(seed)["signals"], as_of=row["as_of"])


def markdown(b):
    lines = [f"# {b['title']} · 產品需求草案", "", f"資料截至 {b['as_of']}。源自「{b['seed']}」。"
             "尚未開發或驗證，所有驗收條件均為提案。", "", "## 使用情境", "",
             f"- 使用者：{b['user']}。假設採購人為{b['buyer']}。",
             f"- 痛點假設：{b['hypothesis']}。現行方式為{b['baseline']}。",
             "", "## MVP 範圍", "", b["mvp"], "", "- 輸入：" + b["input"],
             "- 預期操作與輸出：" + b["output"], "- 限制：" + b["constraint"],
             "- 不包含：" + "、".join(b["excluded"]), "", "## 開發任務與驗收", ""]
    for t in b["tasks"]:
        dependency = "，前置 " + "、".join(t["depends_on"]) if t["depends_on"] else ""
        lines.extend([f"- [ ] {t['id']} {t['work']}{dependency}", "  - " + t["acceptance"]])
    lines.extend(["", "## 七天驗證計畫", "", b["interview"], "", b["test"], "", b["stop"],
                  "", "## 參考資料", "", "案例只支持研究背景，無法證明需求或付費。", ""])
    lines.extend(f"- YC [{r['slug']}]({r['url']})" for r in b["examples"])
    lines.extend(f"- 比較方案 [{r['name']}]({r['url']})" for r in b["alternatives"])
    lines.extend(f"- [{r['forum']} · {r['date']} · {r['kind']}]({r['url']}) {r['summary']}"
                 for r in b["discussions"])
    return "\n".join(lines) + "\n"


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("title")
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    try:
        doc = markdown(brief(args.title))
        if args.output:
            args.output.parent.mkdir(parents=True, exist_ok=True)
            args.output.write_text(doc, encoding="utf8")
        else:
            print(doc, end="")
    except (ValueError, OSError) as exc:
        parser.error(str(exc))
