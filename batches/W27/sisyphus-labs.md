# Sisyphus Labs

- **YC batch:** W27 (company directory)
- **Checked:** 2026-12-20
- **Primary source:** [YC company profile](https://www.ycombinator.com/companies/sisyphus-labs) · [Company site](https://sisyphuslabs.ai)
- **Experiment status:** proposed, not run

## 官方資料 / Source evidence

YC 頁主打 Dori，「像你一樣工作的 super-agent」；官網則列出三個產品：Dori（候補名單中）、終端機 Agent 執行框架 OmO、以及跨機器遠端操作 Agent 的 Doriterm（後兩者標示已可使用）。官網描述 Dori 每個工作各跑一個 coding agent（如 Claude Code、Codex），有自己的電腦、瀏覽器與 email，記得過去的決定，工作「完成並檢查過」才回報。OmO「超過 7 萬 GitHub 星、380 萬次下載」是公司宣稱；官網的「3 GB 匯出 41 秒」是示範文字，不是基準。「檢查」如何進行、記憶如何保存皆不明。

## 可借的做法 / Transferable idea

**編輯推論：** 先用開源工具（OmO）累積開發者，再推需要信任的高階產品（Dori）。另一個可借的設計是「回報前先自我檢查」：把驗收步驟放進 Agent 流程，而不是交給使用者事後抓錯。

## 怎麼驗 / Proposed test

用 10 個附測試的小型程式任務，比較「Agent 直接回報」與「Agent 回報前必須跑測試並附結果」兩種流程。通過條件：使用者收到後需要退回重做的比例下降至少 30%，且總完成時間增加不超過 20%。

## 台灣移植提案 · 程式碼審查摘要

以下是獨立的編輯假設。[YC 來源](https://www.ycombinator.com/companies/sisyphus-labs) 僅供查核上方公司描述。實際成交、競爭優勢及台灣需求未知。

- **問題與使用者**　開發主管遇到「完成回報缺少測試依據」。
- **買方與收費假設**　開發主管所屬團隊的預算負責人，試探團隊月訂閱。
- **時機**　待訪談確認近期是否因「完成回報缺少測試依據」而願意更換流程。
- **移植做法與 MVP**　提交前附自檢結果及失敗案例。單人先用離線表格和合成案例示範，不接正式系統。
- **在地化**　以繁中介面與台灣開發主管核對欄位及簽核習慣。
- **差異與代價**　相較「開發者直接回報完成」，預期降低退回重做次數，但需額外維護範例與判定規則。

### 另案驗證（proposed，尚未執行）

以「開發者直接回報完成」為基準。七天內邀請 3 位開發主管，每人交替使用兩種流程，各處理 10 筆等難度的合成案例。至少 2 人的「退回重做次數」每人總值比基準降低 25% 以上，且各人正確率不下降。出現「未測誤報通過」立即停止並判失敗。樣本不足或基準為零時保留未定，其餘未達標判失敗。
