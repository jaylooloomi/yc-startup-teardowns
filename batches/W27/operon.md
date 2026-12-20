# Operon · YC Winter 2027

Checked: 2026-12-17. This is a desk-research teardown, not product testing.

**Company claim:** The company describes a model that connects engineering documents and plant equipment. Public accuracy across real revisions is unverified.

**Reusable pattern (editorial inference):** Go beyond document search: show which drawing and revision support an equipment relationship. Treat unresolved revision conflicts as unknown.

**Validation proposal:** Use five public or synthetic diagram pairs with seeded conflicts. Pass if all seeded conflicts are flagged and every asserted link has an exact drawing reference. **Status: proposed; not run.**

Sources: [YC profile](https://www.ycombinator.com/companies/operon/jobs) · [Company site](https://operonsolutions.com/en).

## 台灣移植提案 · 營建圖說版本比對

以下是獨立的編輯假設。[YC 來源](https://www.ycombinator.com/companies/operon) 僅供查核上方公司描述。實際成交、競爭優勢及台灣需求未知。

- **問題與使用者**　工務工程師遇到「圖號跨版本失聯」。
- **買方與收費假設**　工務工程師所屬團隊的預算負責人，試探團隊月訂閱。
- **時機**　待訪談確認近期是否因「圖號跨版本失聯」而願意更換流程。
- **移植做法與 MVP**　將變更連回圖號與頁碼。單人先用離線表格和合成案例示範，不接正式系統。
- **在地化**　以繁中介面與台灣工務工程師核對欄位及簽核習慣。
- **差異與代價**　相較「逐頁翻找圖說」，預期降低定位正確版本秒數，但需額外維護範例與判定規則。

### 另案驗證（proposed，尚未執行）

以「逐頁翻找圖說」為基準。七天內邀請 3 位工務工程師，每人交替使用兩種流程，各處理 10 筆等難度的合成案例。至少 2 人的「定位正確版本秒數」每人總值比基準降低 25% 以上，且各人正確率不下降。出現「誤用舊圖」立即停止並判失敗。樣本不足或基準為零時保留未定，其餘未達標判失敗。
