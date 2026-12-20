"""Offline scenario generation. Assumptions are planning inputs, not forecasts."""
import math
from economics import scenario
from discovery import catalog, challenge
from personalize import requirements, validate, personalize

from graph import NEEDS
from research import ROOT, read
from coverage_yc import commercial, expanded as records
from yc import competitors, topics

BUYERS = {"B2B": "business", "B2C": "consumer", "B2G": "government", "mixed": "mixed"}


def plans(profile):
    if 'finance' in profile:
        scenario(profile)
    founder = profile.get("founder", {})
    validate(founder)
    rows = {r["slug"]: r for r in records()}
    for key in ("team_size", "development_weeks", "budget_twd", "target_mrr_twd", "price_twd"):
        if type(profile.get(key)) is not int or profile[key] <= 0:
            raise ValueError(f"expected positive integer for {key}")
    if profile.get("market") != "Taiwan" or profile.get("preferred_customer") not in BUYERS:
        raise ValueError("expected Taiwan and B2B/B2C/B2G/mixed")
    buyer = BUYERS[profile["preferred_customer"]]
    model = profile.get("preferred_model")
    if model not in {r["revenue_model"] for r in rows.values()} - {"unknown", None}:
        raise ValueError("unknown preferred_model")
    evidence = {r["slug"]: r["pages"] for r in commercial()}
    price = profile["price_twd"]
    customers = math.ceil(profile["target_mrr_twd"] / price)
    context = {row["title"]: row for row, *_ in catalog()[0]}
    result = []
    for t in topics(True, profile["team_size"] == 1):
        title = t["title"]
        user, need = NEEDS.get(title, (t.get("user"), t.get("problem")))
        days = 5 + 3 * (5 - t["ease"]) + 2 * (5 - t["solo"])
        cash = 3000 + days * 1000
        if days > 5 * profile["development_weeks"] * profile["team_size"] or cash > profile["budget_twd"]:
            continue
        peers = [rows[s] for s in t["members"]]
        fit = sum((r["customer"] == buyer) + (r["revenue_model"] == model) for r in peers)
        priority = round(0.8 * t["score"] + 10 * fit / max(len(peers), 1), 2)
        fit_detail = personalize(priority, founder, requirements(title, user, peers))
        priority = fit_detail["priority"]
        references = [dict(slug=r["slug"], yc=r["source_url"], as_of=r["as_of"],
                           inferred_buyer=r["customer"], inferred_model=r["revenue_model"],
                           commercial_pages=evidence.get(r["slug"], [])) for r in peers]
        local = competitors(title, exact=True)
        financials = scenario(profile, cash) if "finance" in profile else None
        result.append(dict(title=title, founder_fit=fit_detail, priority=priority,
                           finance=financials, countercase=challenge(context[title], financials),
                           base_score=t["score"], weights=t["weights"],
                           matched_signals=fit, signals_possible=2 * len(peers), priced=t["priced"],
                           hypothesis=need, user=user, references=references,
                           local_competition=dict(status="candidates" if local else "unknown",
                                                  candidates=local, substitute=t["baseline"],
                                                  check=f"向{user}查核兩個現用台灣工具的月費、繁中支援及切換成本"),
                           proposed_mvp=t["task"], baseline=t["baseline"],
                           implementation="離線 Python 原型，合成輸入，人工確認後匯出 CSV，不接正式系統",
                           estimated_person_days=days, assumed_cash_twd=cash,
                           scenario=dict(monthly_twd_per_account=price, accounts=customers,
                                         gross_monthly_twd=price * customers),
                           acquisition=f"從台灣{user}社群招募 5 人，邀請帶一個去識別案例試用",
                           proposed_30_days=["1–7 訪談並紀錄基準耗時", "8–14 製作人工輔助示範",
                                             "15–21 每人交錯測試三筆相同任務", f"22–30 詢問每月 {price} 元試點意願"],
                           success="5 人完成，耗時中位數降低至少 30%，正確率不降，至少 2 人願付費",
                           stop=f"發生「{t['stop']}」即停止。5 人均拒付則放棄。樣本不足或未達其他門檻則待查"))
    return sorted(result, key=lambda r: (-r["priority"], r["title"]))
