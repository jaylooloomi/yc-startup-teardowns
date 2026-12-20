# 研究工作台

[自動評分引擎](../docs/opportunities.md) · [最新驗證排名](../reports/opportunity-ranking.md) · [互動調權](../reports/opportunity-ranking.html)

[五年抽樣](../reports/2022-2026-sample.md) · [產業與客群](../reports/industry-customer.md) · [商業模式](../reports/commercial.md) · [批次統計](../reports/cohorts.md) · [台灣機會排序](../reports/opportunities.md) · [互動式總覽](../reports/dashboard.html)

下載 dashboard.html 後用瀏覽器開啟，無須伺服器。資料內嵌，GitHub 檔案頁只會顯示原始碼。點選一條批次長條即可篩選，星號代表邊界。僅顯示已評估樣本。資料來自 data/classifications/，欄位定義見[分類規範](company-classification.md)。

## 本機指令

在專案根目錄使用 Python 3.12 與 Git。查詢不連線。報告、抽樣和比對預設印到標準輸出。dashboard 會重建指定 HTML，請使用專用路徑。

```sh
python tools/find_source.py --batch W26 --catalog --role unassessed
python tools/find_source.py --batch S26 --catalog --classified
python tools/research.py query --year 2026 --agent-role infrastructure --borderline false
python tools/research.py query --industry finance --customer business --revenue-model subscription
python tools/research.py query --training-supplier true
python tools/commercial_report.py
python tools/research.py report --batch SP26
python tools/research.py report
python tools/research.py dashboard --file reports/dashboard.html
python tools/research.py sample
python tools/check_consistency.py
python -m unittest discover -s tests
```

sample 重算新增 13 批的 510 個抽樣鍵，不抓取網頁。若索引有更新，請用本次擴樣的 Git 版本重現。不要用新的目錄重抽後覆蓋原判。報告未評估欄以整批索引扣除已有分類的公司，篩選不改變這一欄。布林值使用 true、false，未研究可用 none。角色 unknown 表示看過但無法分類。

## 獨立複核

```sh
python tools/research.py blind --file review.csv
python tools/research.py compare --file review.csv
```

匯出到全新檔案，只交付 CSV 與判斷規則給另一位評審。review 欄填 infrastructure、application、other 或 unknown。雙方使用相同樣本與證據日期，無法復原的頁面記錄差異。比對時使用和匯出時一致的篩選與資料版本。缺漏、重複或額外樣本都會中止。矩陣列為原判，欄為複核。每批一致率至少 85% 且基礎設施分歧率不超過 5% 才達門檻。輸出不會修改原判。測試中的模擬答案不代表複核結果。

## 自動報告

[GitHub Actions](../.github/workflows/research.yml) 在 main 推送、PR、手動觸發及排程時執行檢查。台北時間每日 10:30 彙整當日、週一 10:45 彙整前七天、每月一日 11:00 彙整上個月。下載 research artifact 取得批次統計、最新 HTML 及雷達摘要，保留 30 天。工作流只有讀取權，不自動改寫資料。

```sh
python tools/radar_digest.py --period day
python tools/radar_digest.py --period week --end 2026-12-20
python tools/radar_digest.py --period month --end 2026-12-20
```

依日期倒序讀取 data/radar/，顯示已核實的 first_seen 與 launch，按類型與來源連結去重。指定月底以外的日期時只計當月截至該日。依 Git 提交時間比較期初與期末的名單、名稱、連結、分類與產業覆蓋變化；缺少期初版本時不推算。對照新的授權名單可另用[名單核對工具](yc-roster-reconciliation.md)。這套流程依賴上游雷達和索引更新，不會自行抓取 YC 全站，未收錄的轉址或下架無法自動發現。
