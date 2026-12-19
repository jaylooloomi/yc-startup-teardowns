# 跨批次比較：F26 vs W27 的 Agent 基礎設施

- **As of:** 2026-12-20
- **類型:** 桌面研究趨勢報告；不是市場規模估計，也不是實驗結果
- **基準報告:** [W27 趨勢：給 Agent 用的基礎設施](W27-agent-infra.md)（分類規則、名詞定義相同）
- **版本:** 第二版，F26 樣本由 34 家擴大為 68 家

## 一句話結論

**兩批做 Agent 基礎設施的比例沒有可分辨的差異（F26 19%，W27 15%）。** F26 直接建立在 agent 上的公司（基礎設施 + 應用）比例較高（54% vs 35%），且 W27 的值落在 F26 的區間外；**但這個差距完全來自邊界案例的歸類**——兩批都排除邊界案例後是 34% vs 26%，W27 落在 F26 區間內。較穩定的差異是 F26 有更多「給模型的訓練資料／RL 環境」公司（12% vs 3%）。

> 第二版起，W27 已依本報告的「邊界規則」重審（基礎設施 7 → 5），兩批使用完全相同的判斷。詳見 [W27 報告的「第二版變更」](W27-agent-infra.md)。

## 方法

| 項目 | W27 | F26 |
|---|---|---|
| 母體 | 34 家（2026-12-19 公開目錄已上線者） | 239 家（凍結 catalog，與公開目錄 239/239 一致） |
| 評估方式 | 全數評估 34/34 | **隨機抽樣 68/239**（兩批各 34 家） |
| 抽樣 | — | 第 1 批：依 slug 排序後 `random.Random(2026122026).sample(slugs, 34)`；第 2 批：從剩下 205 家以 `random.Random(2026122027).sample(rest, 34)` 抽出。兩批不重複，可重現（見附錄） |
| 資料來源 | 17 家完整拆解 + 17 家官方 YC 頁 | 68 家官方 YC 頁（2026-12-20 全數讀取成功，且頁面皆標示 Fall 2026） |
| 分類規則 | 見基準報告 | 同 W27；第 2 批沿用第 1 批對邊界案例的判斷（見「邊界規則」） |

**為什麼不全數評估 F26：** 逐一讀 239 個 YC 頁等同批次抓取，違反本 repo 的 [AGENTS.md](../AGENTS.md) 與 [YC 條款](https://www.ycombinator.com/legal/)。

**信賴區間：** Wilson 95% 區間，並因樣本佔母體 28% 套用有限母體校正（FPC）。

## 結果

| 分類 | W27（34/34 全數） | F26 第 1 批 | F26 第 2 批 | **F26 合計（68）** | F26 95% 區間（FPC） |
|---|---|---|---|---|---|
| Agent 基礎設施 | 5（15%） | 6（18%） | 7（21%） | **13（19%）** | 13%–29% |
| Agent 驅動的應用 | 7（21%） | 11（32%） | 13（38%） | **24（35%）** | 27%–45% |
| 兩類合計 | 12（35%） | 17（50%） | 20（59%） | **37（54%）** | 44%–64% |
| 其他 | 21（62%） | 17（50%） | 14（41%） | **31（46%）** | 36%–56% |
| 未知 | 1（3%） | 0 | 0 | 0 | — |
| *嚴格：基礎設施（排除邊界）* | *4（12%）* | — | — | *10（15%）* | *9%–24%* |
| *嚴格：兩類合計（排除邊界）* | *9（26%）* | — | — | *23（34%）* | *25%–44%* |

- **Agent 基礎設施：** 兩批 F26 樣本分別是 18% 與 21%，彼此一致；W27 的 15% 在 F26 區間（13%–29%）內，嚴格口徑下 12% 也在 9%–24% 內。**結論：沒有差異。**
- **兩類合計：** W27 的 35% 低於 F26 區間下限（44%）。**但不穩健**——F26 有 11 家應用是邊界案例（Composal、Databuddy、Halmos Labs、Reason、Verno、Vexo、Ascenix、Frontrunner、HABU、Primordiant、Voyager）。兩批都排除邊界案例後，W27 的 26% 落在 F26 的 25%–44% 內。這個差距反映的可能是「F26 的公司更常在頁面上自稱 agent」，而不一定是產品本質不同。
- **基礎設施的敏感度：** 把邊界案例往內或往外調整，F26 為 10–28 家（15%–41%）。上限主要來自「訓練資料／RL 環境」與「可被 agent 呼叫的模型或工具」，依 W27 規則都歸為「其他」。

## 兩批的差異（編輯推論）

### 1. 訓練資料／RL 環境：F26 明顯較多

F26 樣本有 8/68 家（12%，區間 7%–20%）做給模型的訓練資料或環境：Evident Machines、Metalcraft、The Agentic Data Co.、Axonnic、Outworld Labs、Epsilab、ORO AI、Bayworks。W27 全批只有 Sculpta 1 家（3%），低於 F26 區間下限。其中 Epsilab、ORO AI、The Agentic Data Co. 明說是讓模型學 agent 任務或經營業務。**這是三項差異中最穩健的一項**，因為「做訓練資料」的判斷比「是不是 agent」清楚。代表 F26 有一群公司在供應 agent 的訓練端，而不只是執行端。

### 2. F26 的基礎設施：「協作與介面」比「信任」更突出

第一版報告根據第 1 批推論「F26 偏向管理與信任」（6 家中 3 家）。**加入第 2 批後這個推論變弱**：第 2 批 7 家中只有 Papaya（agent 品質優化）屬於這類，合計 4/13。

| 層 | W27（5） | F26 樣本（13） |
|---|---|---|
| 運算／部署 | Tesser | Tilo（共用電腦）、Ample Computer（給 agent 部署的雲）、Graphide（給 agent 的 CI） |
| 工具／網站介面 | AgentWeb | Letter（讓 agent 直接與網站對話） |
| 資料 | Pancake | Plek AI（以 MCP 提供給 agent 的 PE 分析） |
| 多 agent 協作與編排 | Luminary | OpenCrawl、Agent Relay |
| 測試、驗證與品質 | Xulux | Rystic、Axiomat、Papaya |
| 存取控制與安全 | — | Routant |
| 付款 | — | Versine（給 agent 用的銀行） |
| 人與 agent 的介面 | — | antimattr |

**新的觀察：**

- **同層出現直接競爭者。** OpenCrawl 與 Agent Relay 都讓 coding agent 互相傳訊與搜尋紀錄、都開源可自架。W27 報告說「沒有兩家在做同一件事」，在 F26 已不成立。
- **F26 出現 W27 沒有的層：** 存取控制（Routant）、付款（Versine）、人機介面（antimattr）。
- **W27 有的層，F26 都有對應公司**——例如 AgentWeb ↔ Letter（讓 agent 操作網站）、Tesser ↔ Ample Computer（給 agent 的雲端環境）。
- **Graphide vs Jog：** 兩家都做更快更便宜的 CI。Graphide 的 YC 頁寫「為 agent 打造」，歸為基礎設施；W27 的 Jog 只說 agent 讓 CI 問題更嚴重，歸為其他。同一種產品因為自我描述不同而分在兩類，這是依 YC 頁分類的固有限制。

### 3. 應用類：多數賣「做完的工作」

F26 的 24 家應用橫跨醫療（Altair Health、NxtCure Labs、Ascenix）、金融（Elimentary、Volaren、Vouch）、銷售（Frontrunner、Quivly AI）、工業與工程（Faraday、Verno）、消費者（Trepo、Sentient OS、Vexo）。與 W27 相同，多數把自己描述成取代一個職位或外包單位（例如「AI CRO」「自主經營養老院」「替私募信貸跑基金營運」）。

## 邊界規則（兩批 F26 一致套用）

| 情況 | 歸類 | 例子 |
|---|---|---|
| 給模型的訓練資料、RL 環境、基準 | 其他（邊界） | Epsilab、ORO AI、Evident Machines |
| 機器人與自主硬體（包括「agentic 機器人」） | 其他 | Nines、Odin Robotics、Runtime |
| 可被 agent 呼叫的基礎模型或領域工具 | 其他（邊界） | Taan.ai、UXDuck、Nodus Compute |
| 開發者直接使用的自主 agent 產品（coding、創作） | 應用（邊界） | Reason、Composal、Voyager |
| 主要通路是讓客戶自己的 agent 透過 MCP 存取 | 基礎設施（邊界） | Plek AI |
| 頁面明寫「為 agent 打造」的開發工具 | 基礎設施（邊界） | Graphide |

W27 已依此表重審（第二版）：Sisyphus Labs 改為應用、Lucebox 改為其他，另將 Pancake、Fluid、Sculpta、ProtoFlow AI 標為邊界。

## 限制

- 68 家抽樣使基礎設施比例的區間收窄到 13%–29%，足以判斷「與 W27 無差異」，但仍無法分辨 18% 與 24% 這類差異。
- 比較不完全對等：W27 有一半公司依完整拆解分類，F26 全部只依 YC 頁。
- W27 只是目前已上線的 34 家；F26 是完整批次。
- 分類由單一編輯判斷，未做第二人複核；68 家中 29 家（43%）為邊界案例。
- 依自我描述分類會把「頁面上的用詞」與「產品本質」混在一起（見 Graphide vs Jog）。
- 資料差異：Volaren 的 YC 頁描述寫「已向 SEC 註冊」，上線貼文寫「再幾天就會成為」；RATLOG 的標語寫「38 億美元預訂」，上線貼文寫「價值 4 億美元」。本報告不判斷何者正確。

## 下一步

1. **第二人複核：** 請另一位編輯獨立分類 F26 的 68 家與 W27 的 34 家，計算一致率；邊界案例佔四成，這是目前最大的不確定來源。
2. ~~依邊界規則重審 W27~~：已完成（W27 報告第二版）。
3. 已加入 [S26 三批比較](S26-F26-W27-agent-infra.md)，S26 擴樣至 68 家後，訓練端為 7/68，接近 F26 的 8/68。

## 附錄 A：F26 第 1 批（34 家）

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

**名單（slug 排序）：** adalat-ai aikido-technologies antimattr anywhere aviern avout axiomat axonnic composal confetti databuddy evident-machines faraday halmos-labs lyon metalcraft nodus-compute opencrawl outworld-labs reason resin-technologies routant runtime-si rystic shepherd-robotics sona8 stasis sutrix telamont the-agentic-data-co tilo verno vexo volaren

## 附錄 B：F26 第 2 批（34 家）

| 公司 | 分類 | 一句話（依官方描述） |
|---|---|---|
| [Agent Relay](https://www.ycombinator.com/companies/agent-relay) | 基礎設施 | 「團隊 agent 的 Slack」：coding agent 互相傳訊、解決衝突 |
| [Ample Computer](https://www.ycombinator.com/companies/ample-computer) | 基礎設施 | 給 agent 部署網頁應用的一站式雲端 |
| [Graphide](https://www.ycombinator.com/companies/graphide) | 基礎設施（邊界） | 為 coding agent 打造的快速 CI |
| [Letter](https://www.ycombinator.com/companies/letter-dev) | 基礎設施 | 「給 agent 的網站」：讓 agent 直接與網站對話 |
| [Papaya](https://www.ycombinator.com/companies/papaya) | 基礎設施 | 分析 agent 的線上紀錄並自動提交修正 |
| [Plek AI](https://www.ycombinator.com/companies/plek-ai) | 基礎設施（邊界） | 私募股權的公司分析，主要經由客戶的 agent（MCP）存取 |
| [Versine](https://www.ycombinator.com/companies/versine) | 基礎設施 | 給 agent 收付款的消費者銀行 |
| [Altair Health](https://www.ycombinator.com/companies/altair-health) | 應用 | AI 原生診所網路，由系統處理帳務與保險 |
| [Ascenix](https://www.ycombinator.com/companies/ascenix) | 應用（邊界） | 「用 agent 自主經營養老院」；內文描述偏規則式流程 |
| [ChampionEffect](https://www.ycombinator.com/companies/championeffect) | 應用 | 在 Slack／Teams 裡帶員工學 AI 的 AI 教練 |
| [Elimentary](https://www.ycombinator.com/companies/elimentary) | 應用 | 用 agent 跑私募信貸的基金營運 |
| [Frontrunner](https://www.ycombinator.com/companies/frontrunner) | 應用（邊界） | GTM 的基礎設施與 agent，agent 持續研究帳戶與潛在客戶 |
| [HABU](https://www.ycombinator.com/companies/habu) | 應用（邊界） | AI 原生的不動產開發商，內部用 agentic 工作流程 |
| [NxtCure Labs](https://www.ycombinator.com/companies/nxtcure-labs) | 應用 | AI 臨床試驗委託機構，「13 個 AI agent 執行試驗」 |
| [Primordiant](https://www.ycombinator.com/companies/primordiant) | 應用（邊界） | 由 AI 與機器人科學家經營的自主實驗室，提供 API |
| [Quivly AI](https://www.ycombinator.com/companies/quivly-ai) | 應用 | 從既有客戶擴大營收的 agent |
| [Sentient OS](https://www.ycombinator.com/companies/sentient-os) | 應用 | 在 Mac 本機執行的個人 agent |
| [Trepo](https://www.ycombinator.com/companies/trepo) | 應用 | 替家庭採買雜貨的 agent |
| [Vouch](https://www.ycombinator.com/companies/vouchwealth) | 應用 | 給印度專業人士的財富管理 agent |
| [Voyager](https://www.ycombinator.com/companies/voyager) | 應用（邊界） | 給影像與創作工作的開放 agent 框架 |
| [Bayworks](https://www.ycombinator.com/companies/bayworks) | 其他（邊界） | 用智慧眼鏡記錄技師維修，做為機器人訓練資料 |
| [Canos](https://www.ycombinator.com/companies/canos) | 其他 | 以 AI 判讀的犬隻癌症血液檢測 |
| [Dreamscale Labs](https://www.ycombinator.com/companies/dreamscale-labs) | 其他（邊界） | 機器人模型的雲端推論 |
| [Epsilab](https://www.ycombinator.com/companies/epsilab-com) | 其他（邊界） | 以真實資料做長期 RL 環境，提升模型的 agent 能力 |
| [Kairox Systems](https://www.ycombinator.com/companies/kairox-systems) | 其他 | 能飛也能潛水的自主無人機 |
| [Nines](https://www.ycombinator.com/companies/nines) | 其他 | AI 資料中心的維護機器人 |
| [Nitroduck](https://www.ycombinator.com/companies/nitroduck) | 其他 | 以 CRISPR 與 AI 設計作物性狀 |
| [Odin Robotics](https://www.ycombinator.com/companies/odin-robotics) | 其他 | 會自我重新編程的工廠機器人 |
| [ORO AI](https://www.ycombinator.com/companies/oro-ai) | 其他（邊界） | 讓 AI 學經營企業的模擬環境 |
| [RATLOG](https://www.ycombinator.com/companies/ratlog) | 其他 | 可重複使用的重型火箭 |
| [Spine](https://www.ycombinator.com/companies/spine) | 其他 | 由人工專員替新創處理福利、薪資與合規 |
| [Taan.ai](https://www.ycombinator.com/companies/taanai) | 其他（邊界） | 可精準控制的音樂基礎模型，供 agent 與應用以 API 呼叫 |
| [Latent](https://www.ycombinator.com/companies/trylatent) | 其他（邊界） | LLM 的自動後訓練，標記每個回答與 agent 步驟 |
| [UXDuck](https://www.ycombinator.com/companies/uxduck) | 其他（邊界） | 客製無人機的軟體介面，可由 agent 經 MCP 操作 |

**名單（slug 排序）：** agent-relay altair-health ample-computer ascenix bayworks canos championeffect dreamscale-labs elimentary epsilab-com frontrunner graphide habu kairox-systems letter-dev nines nitroduck nxtcure-labs odin-robotics oro-ai papaya plek-ai primordiant quivly-ai ratlog sentient-os spine taanai trepo trylatent uxduck versine vouchwealth voyager
