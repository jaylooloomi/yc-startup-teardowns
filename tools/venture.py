"""Generate evidence-linked venture analysis from a catalog title or local idea."""
import argparse
import json
from pathlib import Path

from brief import resolve
from research import ROOT, read

CHECKS = {
    "direct": "用同一案例並排操作，記錄完成時間、錯誤及切換成本。",
    "adjacent": "先測試既有工具能否設定出相同結果，再問是否需要額外步驟。",
    "substitute": "比較既有替代流程的人工修正次數，確認節省能否抵銷新增成本。",
}


def competition(b):
    archive = read(ROOT / "sources/taiwan/2026-12-20.json")
    seeds = b.get("seeds", [b["seed"]])
    matches = [dict(o, check=CHECKS[o["relation"]]) for o in archive["items"]
               if set(seeds).intersection(o["topics"])]
    direct = any(o["relation"] == "direct" for o in matches)
    tactic = "先爭取單一任務的替換試點" if direct else "保留現有系統，先測試附加流程"
    if not matches:
        tactic = "先訪談找出實際使用的替代工具，再測試單一流程"
    return dict(source_as_of=archive["as_of"], topics=seeds, candidates=matches,
                baseline=b["baseline"], status="inferred", direct_match="indexed" if direct else "unknown",
                strategy=f"{tactic}。讓{b['user']}從「{b['input']}」完成「{b['output']}」。"
                         f"用「{b['baseline']}」作對照，另記重複輸入的負擔。",
                validation="七天內請三位使用者各以十筆合成案例交替測試，至少兩人中位耗時改善 25% 且正確率不降。"
                           "基準為零或樣本不足保留未定。", guardrail=b["stop"],
                caveat="功能與報價為歷史廠商資料，關聯為推論。未收錄不代表不存在。方案範圍與計價期間可能不同。")


def business(b, profile):
    from economics import scenario
    if not isinstance(profile, dict) or profile.get("preferred_model", "subscription") != "subscription":
        raise ValueError("Expected a monthly subscription profile")
    base = scenario(profile)
    price = base["price_twd"]
    options = []
    for p in sorted({max(1, price * 80 // 100), price, (price * 120 + 99) // 100}):
        s = scenario(dict(profile, price_twd=p))
        reason = None
        if s["monthly_surplus_twd"] is None:
            reason = "流失率非零但無新增帳戶可估算獲客成本"
        elif s["steady_break_even_accounts"] is None:
            reason = "扣除變動與補客成本後，單戶貢獻不為正"
        options.append(dict(s, break_even_note=reason, is_base=p == price))
    return dict(status="hypothetical", model="每帳戶月訂閱", payer=b["buyer"],
                value=b["mvp"], acquisition=f"邀請{b['user']}示範現行工作，透過訪談轉介預算決策者。",
                target_mrr_twd=profile["target_mrr_twd"], scenarios=options,
                strategy=f"先以每月 NT$ {price:,} 試報價，對相似客群分組測試上下約 20% 的價格。"
                         "固定功能與支援條件，分別記錄付費試點率、服務工時及拒絕理由。"
                         "排除單戶貢獻非正的方案，資料不足時不指定最佳價。",
                limits="穩態模型以獲客成本補足流失，假定各價格的成本與流失率相同。未含一次性建置費與稅，未驗證需求。")


def plan(b, result, profile, data):
    from brief import markdown
    from decision import market
    from economics import scenario

    comp = result["competition"]
    biz = result["business"]
    base = next(r for r in biz["scenarios"] if r["is_base"])
    costs = base["inputs"]

    def number(v):
        return "未定" if v is None else f"{v:,}"

    lines = [f"# {b['title']} · 創業企劃草案", "",
             "## 摘要", "", f"為{b['user']}解決「{b['hypothesis']}」。{biz['value']}", "",
             f"假設由{biz['payer']}付費，採{biz['model']}，基準月費 NT$ {base['price_twd']:,}。"
             f"穩態損益兩平戶數為 {number(base['steady_break_even_accounts'])}。尚未驗證。",
             "", "## 市場與可取得規模", ""]
    if data is None:
        lines.append("市場母數未知。先查核目標區域與可獨立採購的帳戶數，再估算 TAM、SAM、SOM。")
    else:
        rows = market(data)["scenarios"]
        lines.extend([f"[{data['period']} 年 · {data['scope']}]({data['source']}) 共 {data['units']:,} 單位。"
                      "假設每單位一個帳戶，母數與產品適用性需人工核對。以下為假設情境，年化金額以新台幣計。",
                      "", "| 月費 | 適用率 | 取得率 | 服務上限 | TAM 年額 | SAM 年額 | SOM 年額 | SOM 戶數 | 同價打平戶數 | 試算結果 |",
                      "|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|"])
        for a, row in zip(data["assumptions"], rows):
            p = a["monthly_twd"]
            unit = scenario(dict(profile, price_twd=p))
            be = unit["steady_break_even_accounts"]
            if unit["monthly_surplus_twd"] is None:
                gap = "獲客成本未知"
            elif be is None:
                gap = "單戶貢獻非正"
            else:
                delta = row["accounts"]["SOM"] - be
                gap = f"尚缺 {-delta} 戶" if delta < 0 else f"達標，餘 {delta} 戶"
            y = row["annual_twd"]
            lines.append(f"| {p:,} | {a['eligible_pct']}% | {a['capture_pct']}% | {a['capacity']} | "
                         f"{y['TAM']:,} | {y['SAM']:,} | {y['SOM']:,} | {row['accounts']['SOM']:,} | {number(be)} | {gap} |")
        lines.extend(["", "若 SOM 戶數低於同價打平戶數，該情境不足以覆蓋固定成本。市場假設月費可與下方報價測試不同。"])
    lines.extend(["", "## 競品與切入策略", "", f"資料截至 {comp['source_as_of']}。{comp['caveat']}", ""])
    labels = dict(direct="直接競品", adjacent="相鄰工具", substitute="替代方案")
    for o in comp["candidates"]:
        price = "價格未知" if o["price_twd"] is None else f"NT$ {o['price_twd']:,}（{o['terms'] or '期間未知'}）"
        lines.append(f"- [{o['name']}]({o['source']}) · {labels[o['relation']]} · {o['feature']} · {price}。{o['check']}")
    if comp["direct_match"] == "unknown":
        lines.append("- 直接競品待查。")
    lines.extend(["", comp["strategy"], "", comp["validation"], comp["guardrail"], "",
                  "## 商業模式與定價測試", "", biz["acquisition"], "", biz["strategy"], "",
                  f"假設每月固定支出 {costs['fixed_monthly_twd']:,} 元，每戶變動成本 {costs['variable_per_account_twd']:,} 元。"
                  f"獲客花費 {costs['acquisition_twd']:,} 元，新增 {costs['new_accounts']} 戶，"
                  f"月流失率 {costs['monthly_churn_bps']/100:g}%。目標月收入 NT$ {biz['target_mrr_twd']:,}。",
                  "", "| 月費 | 毛利率 | 打平戶數 | 目標戶數 | 目標戶數下月結餘 | 備註 |",
                  "|---:|---:|---:|---:|---:|---|"])
    for r in biz["scenarios"]:
        lines.append(f"| {r['price_twd']:,} | {r['gross_margin_pct']}% | {number(r['steady_break_even_accounts'])} | "
                     f"{r['target_accounts']} | {number(r['monthly_surplus_twd'])} | {r['break_even_note'] or ''} |")
    lines.extend(["", biz["limits"], "", "## MVP 執行順序", "",
                  "1. 訪談採購人並記錄現行流程，確認能取得去識別案例。",
                  "2. 依下方任務使用合成資料完成原型。先驗收例外與人工複核，再進行對照測試。",
                  "3. 分開記錄任務表現與付費意願，觸發停止條件時暫停試點。", "",
                  "## 附錄 · 產品需求與驗收", "", markdown(b).partition("\n")[2].replace("\n## ", "\n### ")])
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    src = parser.add_mutually_exclusive_group(required=True)
    src.add_argument("title", nargs="?")
    src.add_argument("--idea", type=Path)
    src.add_argument("--prompt")
    parser.add_argument("--index", type=int, default=1)
    parser.add_argument("--profile", type=Path)
    parser.add_argument("--market", type=Path)
    parser.add_argument("--plan", type=Path, help="Write a new Markdown business plan")
    args = parser.parse_args()
    if args.market and not args.plan:
        parser.error("--market requires --plan")
    try:
        b = resolve(args)
        result = dict(title=b["title"], competition=competition(b))
        if args.profile or args.plan:
            profile = read(args.profile or ROOT / "docs/founder-example.json")
            result["business"] = business(b, profile)
        if args.plan:
            doc = plan(b, result, profile, read(args.market) if args.market else None)
            args.plan.parent.mkdir(exist_ok=True, parents=True)
            with args.plan.open("x", encoding="utf8") as stream:
                stream.write(doc)
            result = dict(plan=str(args.plan), status="proposed", example_profile=args.profile is None)
        print(json.dumps(result, ensure_ascii=False, indent=2))
    except (OSError, ValueError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
