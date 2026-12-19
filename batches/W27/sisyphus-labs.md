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
