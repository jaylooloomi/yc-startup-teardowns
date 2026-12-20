"""Derived views. Titles are join keys. All workflow needs are hypotheses."""
from collections import defaultdict

from coverage_yc import expanded as records
from yc import topics

NEEDS = {
    "工廠訂單差異檢查": ("業助", "轉錄時漏看料號或交期差異"),
    "代理操作前核准與收據": ("開發者", "操作紀錄與核准依據分散"),
    "業務會後追蹤草稿": ("業務", "承諾事項缺少追蹤日期"),
    "診所預約改期分流": ("櫃台", "預約與改期訊息混在同一收件匣"),
    "營建圖說版本比對": ("估價員", "規格改版時容易忽略單位變化"),
    "房務交班清單": ("旅宿主管", "跨語言備註在換班時遺漏"),
    "貨運約車衝突檢查": ("調度員", "跨日車次重複安排"),
    "對帳異常清單": ("會計助理", "發票與付款資料難以逐筆核對"),
    "保險文件缺件預檢": ("行政人員", "送件前發現缺件太晚"),
    "電商退貨原因歸類": ("客服", "退貨說法不一致難以統計"),
    "客服工單分流": ("客服主管", "手動分派時可能漏掉急件"),
    "合約條款差異摘要": ("法務助理", "版本更新時金額或日期異動不易察覺"),
    "課程錯題整理": ("教師", "錯題難以對應教材章節"),
    "程式碼審查摘要": ("工程師", "測試失敗訊息分散在多份紀錄"),
    "影音文字校對": ("剪輯師", "字幕人名譯法不一致"),
    "招募面試排程整理": ("招募人員", "多封回覆中的可約時段難以合併"),
}


def views():
    out = defaultdict(list)
    by_model = defaultdict(list)
    for row in records():
        by_model[row["revenue_model"] or "unassessed"].append(row["slug"])
        out["relationships"].append(dict(slug=row["slug"], batch=row["batch"], buyer=row["customer"],
                                         model=row["revenue_model"], source=row["source_url"], kind="inferred"))
    for model, slugs in sorted(by_model.items()):
        out["business-models"].append(dict(model=model, companies=slugs))
    for t in topics():
        key = t["title"]
        user, need = NEEDS.get(key, (t.get("user"), t.get("problem")))
        out["problems"].append(dict(topic=key, hypothesis=need))
        out["personas"].append(dict(topic=key, proposed_user=user))
        out["workflows"].append(dict(topic=key, baseline=t["baseline"], task=t["task"]))
        out["solutions"].append(dict(topic=key, prototype=t["task"], stop=t["stop"]))
        out["competitors"].append(dict(topic=key, unverified_candidates=t["members"]))
        out["opportunities"].append(dict(topic=key, priority=t["score"], priced=t["priced"], n=t["n"]))
        for slug in t["members"]:
            out["relationships"].append(dict(slug=slug, topic=key, kind="keyword_match"))
    return out
