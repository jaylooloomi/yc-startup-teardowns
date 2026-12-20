"""Build commercial evidence tables from local records only."""
from collections import Counter

if __package__:
    from .research import ROOT, read, records
else:
    from research import ROOT, read, records


def cross(rows, key, columns):
    labels = list(Counter(r[key] for r in rows))
    labels.sort(key=lambda name: (-sum(r[key] == name for r in rows), name))
    print("|分類|" + "|".join(columns) + "|合計|")
    print("|---|" + "---:|" * (len(columns) + 1))
    for label in labels + ["總計"]:
        group = [r for r in rows if label == "總計" or r[key] == label]
        counts = Counter(r["customer"] for r in group)
        print("", label, *(counts[k] for k in columns), len(group), "", sep="|")


def report():
    rows = list(records())
    evidence = read(ROOT / "sources/commercial/2026-12-20.json")["items"]
    scoped = {r["slug"]: r for r in evidence}
    columns = ["business", "consumer", "government", "mixed", "unknown"]
    print("# 商業模式與客群交叉分析 · 2026-12-20\n")
    print("每家公司一列。客群指推估的購買方，公開報價不代表成交、營收占比或獲利。"
          "橫向 mixed 是企業和個人都有方案，縱向 mixed 是多種收費方式。\n")
    print("本輪 663 筆待查收費中，177 筆可分類。另更新 Tesser，加上原有 Melso，共 179/680 筆可判定。"
          "184 筆原未知客群中有 105 筆新增推論。財務證據有限，不能外推全體 YC。\n")
    print("## 如何讀取證據\n")
    print("以 [YC-OSS](https://github.com/yc-oss/api) 的網址及分類標籤作線索，"
          "對照原摘要、公司首頁、可見方案及部分搜尋結果。只檢視公開文字，動態頁與議價合約可能漏列。"
          "613 筆有限頁面檢視、44 筆無法取得、6 筆缺站址、4 筆僅搜尋結果、2 筆產品身分有疑義。"
          "這些是查閱狀態，無法取得不代表沒有付費產品。\n")
    print("新增客群推論中 28 筆採用第三方標籤或公司介紹，其餘採官網定位或方案，均未查驗實際付款。"
          "例如開發工具有企業方案可判為商用，不能據此斷言企業占收入多數。"
          "公開月費含固定配額歸訂閱；另列超額用量、硬體加月費等歸混合。"
          "交易抽成與按 API 呼叫量收費分開。未知包含證據不足、只見免費額度或無法辨識收費週期。\n")
    print("## 收費方式 × 客群\n")
    cross(rows, "revenue_model", columns)
    print("\n## 產業 × 客群\n")
    cross(rows, "industry", columns)
    print("\n## 待查證項目\n")
    print("先核對有報價但付款方不明的公司，再補報價缺口。"
          "用公司方案、採購案例或合約確認，不能把免費使用者當成付費客戶。\n")
    for model, customer in [(True, False), (False, True), (False, False)]:
        subset = [r for r in rows if (r["revenue_model"] != "unknown") == model
                  and (r["customer"] != "unknown") == customer]
        print(f"- 收費{'可判定' if model else '未知'}、客群{'可判定' if customer else '未知'} {len(subset)} 家")
    print("\n## 下一步：驗證台灣小團隊的收費假設\n")
    print("在有報價的樣本中，訂閱占 108/179。這個比例受公開定價的選擇偏差影響。"
          "優先測試[工廠訂單差異檢查](opportunities.md)的兩種報價。"
          "月費參考 Brickanta 的席位模式，按量參考 Graphide 的計量方式。"
          "跨產業只借用計費單位，金額是測試假設。\n")
    print("提案，尚未執行。兩週內請 10 名不同工廠的採購決策者使用合成訂單，"
          "交替展示每廠每月 NT$1,500 與每張 NT$5，兩者在每月 300 張時持平。"
          "先問現行每月單量，再讓對方選方案或拒絕。至少 3 家同意具體試用日期且其中 2 家接受同一報價才進入試點。"
          "若發生金額或數量錯誤即暫停；不用真實訂單、不收款、不把意願當成交。\n")
    print("\n## 可核對的收費方式\n")
    print("本輪來源見[調查紀錄](../sources/commercial/2026-12-20.json)。"
          "W27 另查六家客群時，也更新了 Tesser 的收費方式。\n")
    print("|公司|批次|模式|客群|判斷依據|\n|---|---|---|---|---|")
    for row in sorted(rows, key=lambda r: r["slug"]):
        if row["revenue_model"] == "unknown":
            continue
        slug = row["slug"]
        if slug in scoped:
            url = scoped[slug]["pricing_source"]
            reason = scoped[slug]["pricing_note"]
        else:
            url = f"../batches/{row['batch']}/{slug}.md"
            reason = "既有拆解記錄"
        print(f"|[{slug}]({url})|{row['batch']}|{row['revenue_model']}|{row['customer']}|{reason}|")


    print("\n## 尚缺證據的優先核對清單\n")
    print("完整缺口可用 `python tools/research.py query --revenue-model unknown` 查詢。"
          "此處優先列出買方不明或網站無法核對者。\n")
    print("|公司|批次|客群|模式|核對線索|\n|---|---|---|---|---|")
    for row in sorted(rows, key=lambda r: (r["revenue_model"] == "unknown", r["slug"])):
        item = scoped.get(row["slug"], {})
        status = item.get("status", "prior")
        if row["customer"] != "unknown" and (row["revenue_model"] != "unknown" or status == "limited_review"):
            continue
        print(f"|[{row['slug']}]({row['source_url']})|{row['batch']}|{row['customer']}|{row['revenue_model']}|{status}|")


if __name__ == "__main__":
    report()
