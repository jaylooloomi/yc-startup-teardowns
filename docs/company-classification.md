# 公司分類 v1

[JSON Schema 2020-12](../schemas/company-classification.schema.json) · [分類資料](../data/classifications/) · [跨批比較](../reports/S26-F26-W27-agent-infra.md)

以公司在評估當日的主要產品為單位。每批一個 JSON 陣列，以 `batch + slug` 連回目錄、補充名單或 manifest。每家公司只保留一筆現行判斷，修改要在報告說明原因並用 Git 保留舊版。不要把未評估的目錄公司補成「其他」。新證據放在 sources/，分類資料只保存判斷、摘要和出處。

## 如何填寫

| 欄位 | 判準 |
|---|---|
| schema_version、batch、slug | 版本固定為 1。批次須與檔名相同，slug 沿用索引鍵，改名先核對轉址。 |
| as_of、source_url、report | 依據的評估日期 YYYY-MM-DD、索引中的 YC 連結、專案內報告路徑。轉檔不刷新日期。 |
| evidence_kind、rationale | 標示整筆分類的證據性質，附簡短判斷理由。observed 為直接觀察，claimed 為公司自述，inferred 為編輯推論，unknown 為不足判定。產品自述不代表成效已驗證。 |
| agent_role | infrastructure 提供建立、執行或測試 agent 的工具。application 由自家 agent 代辦工作。other 有足夠資料判為其餘產品。unknown 表示資訊不足。 |
| borderline | 可合理歸入另一類時填 true。嚴格比較只扣除分子中的邊界案例，分母不變。 |
| training_supplier | 對外供應模型訓練資料或 RL 環境填 true。只供評測基準、自用資料或模型部署不計。false 代表本輪未列入，null 表示未判定。此欄與角色交叉，不能相加。 |
| industry | 依主要使用場景選一個產業，跨產業通用工具填 horizontal。 |
| customer | 依主要付費者選 business、consumer、government 或 mixed。使用者與付費者分開判斷。 |
| revenue_model | 依公開收費方式選訂閱、按量、抽成、授權、銷售、服務、廣告等。沒有定價依據時不得由產品形式猜測。 |

選項以 Schema 的 enum 為準。後三欄 null 表示尚未研究，unknown 表示研究後仍無法確認，other 表示有證據但選項未涵蓋。若新增欄位判斷，將依據及個別證據性質寫入報告，混合判斷整筆標為 inferred。變更欄位或分類含義時升版，並同步更新檢查與測試。

## 初始資料與檢查

以下為初版狀態。[擴樣後](research.md) 已有 680 筆，[產業與客群](../reports/industry-customer.md) 已全數評估，[收費方式](../reports/commercial.md) 已評估 680 筆，179 筆有可分類的公開證據。

2026-12-20 的 [S26](../data/classifications/S26.json)、[F26](../data/classifications/F26.json)、[W27](../data/classifications/W27.json) 共 170 筆，沿用三份報告附錄與訓練端名單，未重新查頁或獨立複核。產業、客群、收費模式均尚未研究。例見 W27 的 AgentWeb（基礎設施）與 Opsis（資訊不足）。分類分歧沿用 [F26 邊界規則](../reports/F26-vs-W27-agent-infra.md)。

執行 `python tools/check_consistency.py` 離線檢查欄位、列舉值、日期、重複鍵、索引與報告路徑。這是 v1 專用檢查。執行 `python -m unittest discover -s tests` 核對既有樣本數、分類、邊界及訓練端總數。擴樣時一併更新報告與預期值。
