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


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    src = parser.add_mutually_exclusive_group(required=True)
    src.add_argument("title", nargs="?")
    src.add_argument("--idea", type=Path)
    src.add_argument("--prompt")
    parser.add_argument("--index", type=int, default=1)
    parser.add_argument("--profile", type=Path)
    args = parser.parse_args()
    try:
        b = resolve(args)
        result = dict(title=b["title"], competition=competition(b))
        if args.profile:
            result["business"] = business(b, read(args.profile))
        print(json.dumps(result, ensure_ascii=False, indent=2))
    except (OSError, ValueError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
