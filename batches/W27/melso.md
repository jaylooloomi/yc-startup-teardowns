# Melso

- **YC batch:** W27 (company directory)
- **Checked:** 2026-12-20
- **Primary source:** [YC company profile](https://www.ycombinator.com/companies/melso) · [Company site](https://melso.ai)
- **Experiment status:** proposed, not run

## 官方資料 / Source evidence

YC 頁定位為「自動駕駛的記帳、報稅與薪資」：由 AI agent 做記帳，數字由自家的帳本、稅務與薪資引擎計算，「沒有模型在報稅表上做算術」。官網是西班牙的線上會計事務所（gestoría），對象為自雇者與小公司，提供季度與年度報稅，並由專業人員向稅務機關申報；同時提供 API 與 MCP 連接。宣稱「超過 1,000 家公司信任」、提供錯誤賠償上限，並公開月費。官網註明銀行自動連接「尚未提供」。引擎是否為規則式、AI 與引擎的分工細節不明。

## 可借的做法 / Transferable idea

**編輯推論：** 讓模型負責「理解與分類」，讓確定性的程式負責「計算」，最後由人簽核申報。這是把 LLM 用在高錯誤成本領域的清楚分工，比單純「AI 會計」更可信。另一點是同時賣服務與 API：同一套引擎既服務終端客戶，也能讓別的產品嵌入。

## 怎麼驗 / Proposed test

用 30 張合成發票，比較「模型直接算出稅額」與「模型只抽取欄位、由固定規則計算」兩種流程。通過條件：規則流程的稅額錯誤為 0，且模型直接計算組至少出現 1 筆錯誤；若兩組都為 0，結果判為 inconclusive。
