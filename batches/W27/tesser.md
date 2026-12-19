# Tesser

- **YC batch:** W27 (company directory)
- **Checked:** 2026-12-20
- **Primary source:** [YC company profile](https://www.ycombinator.com/companies/tesser) · [Company site](https://tesser.sh/)
- **Experiment status:** proposed, not run

## 官方資料 / Source evidence

YC 頁將它定位為「給開發用的拋棄式雲端 VM」，主要使用者是 coding agent：讓 Agent 在雲端開機跑 dev server、測試、CI 和瀏覽器工作，程式碼仍留在筆電上。開機環境來自預先做好的 snapshot（含程式碼、依賴、快取），也宣稱 GitHub Actions 可沿用同一份 snapshot，並可跑在 Tesser、使用者自己的 AWS 或自有 Linux 主機上。「幾秒內開機」是公司宣稱，未見基準數據；價格、隔離方式不明。

## 可借的做法 / Transferable idea

**編輯推論：** 把「環境準備」做成可重用的 snapshot，讓 Agent 和 CI 從同一個起點開始，而不是每次重裝依賴。另一個值得借的點是官網直接寫給 Agent 看的安裝步驟——產品的第一個使用者是 Agent，不是人。

## 怎麼驗 / Proposed test

拿一個有依賴安裝步驟的範例專案，比較「每次全新安裝」與「從預建 snapshot 啟動」各 10 次到測試開始執行的時間。通過條件：中位數縮短至少 50%，且兩種方式的測試結果一致。
