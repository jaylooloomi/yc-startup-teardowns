# Pancake

- **YC batch:** W27 (company directory)
- **Checked:** 2026-12-20
- **Primary source:** [YC company profile](https://www.ycombinator.com/companies/pancake) · [Company site](https://pancake.ai/)
- **Experiment status:** proposed, not run

## 官方資料 / Source evidence

YC 頁定位為「給 Agent 用的 GTM 資料倉儲」。官網說明把 CRM、產品使用數據、對話、名單補充與購買訊號整合成同一個即時視圖，列出 HubSpot、Salesforce、PostHog、Stripe 等整合；Agent 負責追蹤購買訊號、依成交與流失調整理想客戶輪廓、產生外聯序列與名單、標記加購與流失風險。「390+ 家公司信任」「7 天產生 pipeline」「10%+ 回覆率」皆為公司宣稱，後兩者未指明來源客戶。資料同步方式、資料模型與資安細節不明。

## 可借的做法 / Transferable idea

**編輯推論：** 產品不是另一個 Agent，而是讓所有 Agent 共用的資料層——賣的是「Agent 的上下文」。對已經用多個 SaaS 的團隊，價值在回答跨工具的問題（例如「哪些客戶使用量下降又剛換了窗口」），單一工具做不到。

## 怎麼驗 / Proposed test

建立三份合成資料（CRM、產品使用、帳單），準備 10 個跨工具問題。比較 Agent「分別查三個來源」與「查一份合併後的資料表」的答對數與耗時。通過條件：合併組答對數不低於分開組，且耗時中位數減少至少 30%。
