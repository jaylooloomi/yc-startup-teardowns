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

## 台灣移植提案 · 軟體測試案例整理

以下是獨立的編輯假設。[YC 來源](https://www.ycombinator.com/companies/tesser) 僅供查核上方公司描述。實際成交、競爭優勢及台灣需求未知。

- **問題與使用者**　測試工程師遇到「測試環境互相污染」。
- **買方與收費假設**　測試工程師所屬團隊的預算負責人，試探團隊月訂閱。
- **時機**　待訪談確認近期是否因「測試環境互相污染」而願意更換流程。
- **移植做法與 MVP**　每次從相同快照建立一次性環境。單人先用離線表格和合成案例示範，不接正式系統。
- **在地化**　以繁中介面與台灣測試工程師核對欄位及簽核習慣。
- **差異與代價**　相較「多次測試沿用環境」，預期降低重現失敗次數，但需額外維護範例與判定規則。

### 另案驗證（proposed，尚未執行）

以「多次測試沿用環境」為基準。七天內邀請 3 位測試工程師，每人交替使用兩種流程，各處理 10 筆等難度的合成案例。至少 2 人的「重現失敗次數」每人總值比基準降低 25% 以上，且各人正確率不下降。出現「跨案例殘留」立即停止並判失敗。樣本不足或基準為零時保留未定，其餘未達標判失敗。
