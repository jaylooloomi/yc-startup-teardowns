# 跨批次比較：F26 vs W27 的 Agent 基礎設施

- **As of:** 2026-12-20
- **類型:** 桌面研究趨勢報告；不是市場規模估計，也不是實驗結果
- **基準報告:** [W27 趨勢：給 Agent 用的基礎設施](W27-agent-infra.md)（分類規則、名詞定義相同）

## 一句話結論

**F26 的抽樣結果與 W27 沒有可分辨的差異：兩批都大約五分之一做 Agent 基礎設施。** F26 樣本中直接建立在 agent 上的公司（基礎設施 + 應用）比例較高（50% vs 38%），但在 34 家的樣本量下，這個差距落在誤差範圍內，不能當成趨勢。

## 方法

| 項目 | W27 | F26 |
|---|---|---|
| 母體 | 34 家（2026-12-19 公開目錄已上線者） | 239 家（凍結 catalog，與公開目錄 239/239 一致） |
| 評估方式 | 全數評估 34/34 | **隨機抽樣 34/239** |
| 抽樣 | — | 依 slug 排序後以 `random.Random(2026122026).sample(slugs, 34)` 抽出，可重現（見附錄） |
| 資料來源 | 17 家完整拆解 + 17 家官方 YC 頁 | 34 家官方 YC 頁（2026-12-20 全數讀取成功，且頁面皆標示 Fall 2026） |
| 分類規則 | 見基準報告 | 同 W27，不另訂規則 |

**為什麼不全數評估 F26：** 逐一讀 239 個 YC 頁等同批次抓取，違反本 repo 的 [AGENTS.md](../AGENTS.md) 與 [YC 條款](https://www.ycombinator.com/legal/)。抽樣讓讀取量與 W27 相同。

**信賴區間：** 以 Wilson 95% 區間估計。因為樣本佔母體 14%，套用有限母體校正後區間會再窄約 7%；下表列未校正的（較保守）數值。

## 結果

| 分類 | W27（34/34 全數） | F26（34/239 抽樣） | F26 95% 區間 |
|---|---|---|---|
| Agent 基礎設施 | 7（21%） | **6（18%）** | 8%–34% |
| Agent 驅動的應用 | 6（18%） | 11（32%） | 19%–49% |
| 兩類合計 | 13（38%） | 17（50%） | 34%–66% |
| 其他 | 20（59%） | 17（50%） | — |
| 未知 | 1（3%） | 0 | — |

- **Agent 基礎設施：** W27 的 21% 落在 F26 區間（8%–34%）中央，兩批看不出差別。
- **兩類合計：** W27 的 38% 也在 F26 區間（34%–66%）內。F26 較高可能是真的，也可能是抽樣誤差；要分辨需要更大的樣本或全數評估。
- **敏感度：** F26 有 15 家邊界案例（見附錄）。把邊界案例往外或往內調整，基礎設施在 5 到 13 家之間（15%–38%）。上限中有 3 家來自做「給模型的訓練資料／RL 環境」的公司——W27 規則把這類（例如 Sculpta）歸為「其他」，F26 照做。

## 兩批的差異（編輯推論，樣本小，僅供參考）

### 1. F26 的基礎設施偏向「管理與信任」

| 層 | W27 | F26 |
|---|---|---|
| 運算／執行環境 | Tesser、Lucebox | Tilo（給 agent 的共用電腦） |
| 工具／資料 | AgentWeb、Pancake | — |
| 編排與管理 | Luminary、Sisyphus Labs | OpenCrawl（coding agent 互相搜尋與傳訊） |
| 測試與驗證 | Xulux | Rystic（模擬環境測試 agent）、Axiomat（形式化驗證 agent 查詢） |
| 存取控制與安全 | — | Routant（agent 的零信任存取層） |
| 人與 agent 的介面 | — | antimattr（控制 agent 的耳機與戒指） |

W27 的基礎設施多在「讓 agent 能做事」（運算、工具、資料）；F26 樣本的 6 家中有 3 家在「確保 agent 做對、只做被允許的事」（Rystic、Axiomat、Routant），另有 2 家處理「很多 agent 同時運作」（OpenCrawl、antimattr）。這與 W27 報告觀察到的「驗證 agent 產出」模式一致，在 F26 已經出現獨立成公司的產品。

### 2. F26 的應用類更多、範圍更廣

F26 樣本有 11 家 agent 驅動的應用，橫跨工業後勤（Faraday）、工程設計（Verno、Confetti）、臨床資料（Sutrix）、投資（Volaren）、生技實驗（Halmos Labs）、軟體開發（Reason、Composal）。與 W27 相同，多數賣的是「做完的工作」而不是軟體席位。

### 3. 「訓練資料／RL 環境」在 F26 較常見

F26 樣本有 5 家做給 AI 模型的訓練資料或環境（Evident Machines、Metalcraft、The Agentic Data Co.、Axonnic、Outworld Labs），W27 全批只有 Sculpta 1 家。其中 The Agentic Data Co. 明說是讓模型在「agentic 任務」上訓練，另兩家（Evident Machines、Metalcraft）訓練模型做工程與科學實驗工作。若這個差異屬實，代表 F26 有一群公司在為 agent 的「訓練端」供貨，而不只是「執行端」。**需要更大的樣本確認。**

## 限制

- F26 是 34 家抽樣，區間很寬；能排除「F26 做 agent 基礎設施的比例超過 34%」，但無法分辨 15% 與 25% 這類差異。
- 比較不完全對等：W27 有一半公司依完整拆解分類，F26 全部只依 YC 頁；資訊多寡不同可能影響歸類。
- W27 只是目前已上線的 34 家（之後還會增加）；F26 是完整批次。早上線的公司不一定代表整批。
- 分類由單一編輯判斷，未做第二人複核；F26 有將近一半（15/34）是邊界案例，規則在「訓練資料」與「coding agent 產品」上最不穩定。
- 資料差異：Volaren 的 YC 頁描述寫「已向 SEC 註冊」，同頁的上線貼文寫「再幾天就會成為 SEC 註冊投資顧問」。本報告不判斷何者正確。

## 下一步

1. **縮小區間：** 再抽 F26 的 34 家（換種子）合併成 68 家，或改比較 S26／W26 以增加批次數。
2. **補強規則：** 為「訓練資料／RL 環境」與「給開發者用的 coding agent」各寫一條明確的歸類規則，並回頭重分 W27，避免兩批用不同的邊界判斷。
3. **第二人複核：** 請另一位編輯獨立分類同一份名單，計算一致率。

## 附錄：F26 抽樣 34 家分類明細

全部依據官方 YC 頁（2026-12-20）。「邊界」表示可合理歸入其他類。

| 公司 | 分類 | 一句話（依官方描述） |
|---|---|---|
| [antimattr](https://www.ycombinator.com/companies/antimattr) | 基礎設施（邊界） | 控制 agent 的語音耳機與戒指，給「跑很多 agent 的人」 |
| [Axiomat](https://www.ycombinator.com/companies/axiomat) | 基礎設施 | 用形式化驗證確保 agent 的資料查詢正確 |
| [OpenCrawl](https://www.ycombinator.com/companies/opencrawl) | 基礎設施 | 讓 coding agent 互相搜尋紀錄與傳訊 |
| [Routant](https://www.ycombinator.com/companies/routant) | 基礎設施 | agent 的零信任存取層，設定哪些動作需人工審核 |
| [Rystic](https://www.ycombinator.com/companies/rystic) | 基礎設施 | 在模擬環境中測試 agent 與程式變更 |
| [Tilo](https://www.ycombinator.com/companies/tilo) | 基礎設施 | 給 AI agent 共用的作業系統／電腦 |
| [Composal](https://www.ycombinator.com/companies/composal) | 應用（邊界） | 常駐的工程 agent 與 QA agent |
| [Confetti](https://www.ycombinator.com/companies/confetti) | 應用 | 用白話提示做硬體，agent 處理 CAD 與採購 |
| [Databuddy](https://www.ycombinator.com/companies/databuddy) | 應用（邊界） | AI 資料分析師；也開放給 coding agent 存取 |
| [Faraday](https://www.ycombinator.com/companies/faraday) | 應用 | 用 agent 跑工業公司的後勤作業 |
| [Halmos Labs](https://www.ycombinator.com/companies/halmos-labs) | 應用（邊界） | 協調 agent 做研究，以 API 委託實體實驗 |
| [Reason](https://www.ycombinator.com/companies/reason) | 應用（邊界） | 自主雲端 agent，從 issue 做到 PR |
| [Sona8](https://www.ycombinator.com/companies/sona8) | 應用 | 語音 agent 訪談員工、整理工作流程 |
| [Sutrix](https://www.ycombinator.com/companies/sutrix) | 應用 | agent 清理醫院臨床資料 |
| [Verno](https://www.ycombinator.com/companies/verno) | 應用（邊界） | AI 執行工廠工程文件修改，工程師核准 |
| [Vexo](https://www.ycombinator.com/companies/vexo) | 應用（邊界） | 會主動行動的 AI 手環，可接上既有 agent |
| [Volaren](https://www.ycombinator.com/companies/volaren) | 應用 | 給散戶的個人投資 agent |
| [Adalat AI](https://www.ycombinator.com/companies/adalat-ai) | 其他 | 法院用的 AI 系統（轉錄、口述命令） |
| [Aikido Technologies](https://www.ycombinator.com/companies/aikido-technologies) | 其他 | 風力供電的離岸資料中心 |
| [Anywhere](https://www.ycombinator.com/companies/anywhere) | 其他（邊界） | 社交地圖，內建 AI 導覽 |
| [Aviern](https://www.ycombinator.com/companies/aviern) | 其他 | 無人貨運飛機 |
| [Avout](https://www.ycombinator.com/companies/avout) | 其他 | 硬體公司的資產擔保融資 |
| [Axonnic](https://www.ycombinator.com/companies/axonnic) | 其他 | 以肌電訊號蒐集機器人訓練資料 |
| [Evident Machines](https://www.ycombinator.com/companies/evident-machines) | 其他（邊界） | 電機工程的 AI 基準與 RL 環境 |
| [Lyon](https://www.ycombinator.com/companies/lyon) | 其他 | 以企業事件資料訓練的基礎模型 |
| [Metalcraft](https://www.ycombinator.com/companies/metalcraft) | 其他（邊界） | 教前沿模型做實驗科學的任務 |
| [Nodus Compute](https://www.ycombinator.com/companies/nodus-compute) | 其他（邊界） | GPU 虛擬化；可由 coding agent 操作 |
| [Outworld Labs](https://www.ycombinator.com/companies/outworld-labs) | 其他 | 機器人模擬平台 |
| [Resin Technologies](https://www.ycombinator.com/companies/resin-technologies) | 其他（邊界） | 依規格設計製造電子硬體，內部用 AI 工具 |
| [Runtime](https://www.ycombinator.com/companies/runtime-si) | 其他（邊界） | 「agentic」機器人大腦 |
| [Shepherd Robotics](https://www.ycombinator.com/companies/shepherd-robotics) | 其他 | 資料中心與製造業的技術工作機器人 |
| [Stasis](https://www.ycombinator.com/companies/stasis) | 其他 | 以眼動判讀大腦狀態的智慧眼鏡 |
| [Telamont](https://www.ycombinator.com/companies/telamont) | 其他（邊界） | AI 抓出營建文件錯誤 |
| [The Agentic Data Co.](https://www.ycombinator.com/companies/the-agentic-data-co) | 其他（邊界） | 語音模型的訓練資料與 RL 環境 |

**抽樣名單（slug 排序）：** adalat-ai aikido-technologies antimattr anywhere aviern avout axiomat axonnic composal confetti databuddy evident-machines faraday halmos-labs lyon metalcraft nodus-compute opencrawl outworld-labs reason resin-technologies routant runtime-si rystic shepherd-robotics sona8 stasis sutrix telamont the-agentic-data-co tilo verno vexo volaren
