# W27 趨勢：給 Agent 用的基礎設施

- **As of:** 2026-12-20
- **類型:** 桌面研究趨勢報告；不是市場規模估計，也不是實驗結果
- **資料來源:** 34 家公司的官方 YC 頁（全部於 2026-12-20 讀取成功）；其中 17 家另有完整拆解（[data/index.json](../data/index.json)）
- **版本:** 第二版，依 [F26 報告](F26-vs-W27-agent-infra.md)「邊界規則」一節重審（見「第二版變更」）

## 範圍定義

| 項目 | 定義 |
|---|---|
| 母體 | YC Winter 2027。已知 34 家（凍結 catalog 30 + 已驗證補充 1 + 逐一確認的 manifest 3），與 2026-12-19 公開目錄的 34/34 已上線公司一致（見 [docs/yc-cohort-cross-check-2026-12-19.md](../docs/yc-cohort-cross-check-2026-12-19.md)）。目錄註明之後還會有公司上線，本報告只涵蓋這 34 家。 |
| 評估方式 | **全數評估（34/34）**，不抽樣。17 家依既有拆解分類；另 17 家依官方 YC 頁的標語與描述分類，未讀公司官網。 |
| 單位 | 一家公司一筆，只歸一類，以 YC 頁描述的主要產品為準。 |
| 未知 | 頁面資訊不足以判斷者列為未知，不歸入任何一類。 |

**分類規則：**

- **Agent 基礎設施**：產品的主要使用者是 AI agent，或打造／執行 agent 的開發者——提供 agent 需要的執行環境、工具、資料、編排或測試。
- **Agent 驅動的應用**：用自家 agent／自主 AI 完成工作，賣給客戶的是結果（服務），客戶不需要自己操作 agent。
- **其他**：主要產品與 agent 無直接關係（含一般 AI 模型、AI 輔助工具、硬體等）。

## 結果

| 分類 | 數量（/34） | 比例 | 公司 |
|---|---|---|---|
| Agent 基礎設施 | **5** | 15% | AgentWeb、Tesser、Pancake、Luminary、Xulux |
| Agent 驅動的應用 | **7** | 21% | Melso、Asterline、Care GP、LinkLane、Rote、Render、Sisyphus Labs |
| 其他 | 21 | 62% | 見附錄 |
| 未知 | 1 | 3% | Opsis |

**兩類合計 12/34（35%）的公司，主要產品直接建立在 agent 上。**

**敏感度：** 有 8 家是邊界案例（見下與附錄）。把邊界案例全部往外或往內調整，Agent 基礎設施的數量落在 **4 到 10 家（12%–29%）**（下限排除 Pancake；上限納入 Sisyphus Labs、Lucebox、Jog、Fluid 與未知的 Opsis）。

| 邊界案例 | 本報告歸類 | 適用規則／理由 |
|---|---|---|
| Sisyphus Labs | 應用 | YC 頁的主要產品是 Dori（「super-agent」）；開發者直接使用的自主 agent 產品歸應用（同 F26 的 Reason、Voyager）。已上線的 OmO、Doriterm 屬執行 agent 的工具，若以它們為主則歸基礎設施。 |
| Lucebox | 其他 | 本地推論工作站；YC 頁提到開發者可把 Claude Code 等指向自己的硬體，但標語未寫「為 agent 打造」——可被 agent 使用的 AI 運算歸其他（同 F26 的 Nodus Compute）。 |
| Pancake | 基礎設施 | 「給 agent 的 GTM 資料倉儲」，主要通路是客戶自己的 agent（同 F26 的 Plek AI）。官網也描述自家 agent 執行外聯，可視為應用（同 F26 的 Frontrunner）。 |
| Jog | 其他 | 更便宜的 CI；agent 是需求來源，但頁面未寫「為 agent 打造」（對照 F26 的 Graphide 歸基礎設施）。 |
| Render | 應用 | 「AI CMO」自主執行行銷；頁面沒用 agent 一詞，但描述的是自主代辦服務。 |
| Fluid | 其他 | 給 AI 工作負載的運算，頁面未提 agent（同 F26 的 Nodus Compute）。 |
| Sculpta | 其他 | 給模型的訓練資料（同 F26 的訓練資料／RL 環境類）。 |
| ProtoFlow AI | 其他 | 工程師在同一工作區與 AI 協作的設計工具，不是 agent 代勞（對照 F26 的 Confetti 歸應用）。 |

## 第二版變更

第一版（commit `53d3d80`）的分類早於 F26 報告，邊界判斷未成文。第二版逐一套用 F26 報告的邊界規則：

| 公司 | 第一版 | 第二版 | 原因 |
|---|---|---|---|
| Sisyphus Labs | 基礎設施 | 應用（邊界） | 以 YC 頁的主要產品 Dori 為準，適用「開發者直接使用的自主 agent 產品」 |
| Lucebox | 基礎設施 | 其他（邊界） | 適用「可被 agent 使用的 AI 運算」 |
| Pancake | 基礎設施 | 基礎設施（標為邊界） | 適用「主要通路是客戶自己的 agent」 |
| Fluid、Sculpta、ProtoFlow AI | 其他 | 其他（標為邊界） | 與 F26 同類公司的邊界標記一致 |

結果：基礎設施 7 → 5（21% → 15%），應用 6 → 7，兩類合計 13 → 12（38% → 35%）。第一版「約五分之一」的結論改為「約六分之一」，但仍在 F26 的區間（13%–29%）內。

## Agent 基礎設施：在堆疊中的位置

| 層 | 解決的問題 | 公司 |
|---|---|---|
| 運算／執行環境 | Agent 在哪裡跑程式、測試 | Tesser（雲端開發機） |
| 工具／動作 | Agent 如何可靠地操作網站 | AgentWeb |
| 資料／上下文 | Agent 從哪裡拿到跨工具的資料 | Pancake |
| 編排與管理 | 誰分派工作、怎麼追蹤與驗收 | Luminary |
| 可用性測試 | 別人的工具，agent 找不找得到、用不用得了 | Xulux |

5 家各在一層，沒有兩家做同一件事。**編輯推論：** 這比較像 agent 堆疊各層同時出現新公司，而不是擠在單一賽道（F26 已出現同層競爭者，見比較報告）。所有功能均為公司宣稱。

**相鄰的訊號（不計入基礎設施）：** Jog（agent 帶來的 CI 負載）、Fluid（給 AI 工作負載的運算）與 Lucebox（可跑 coding agent 的本地推論工作站）都在處理 AI／agent 造成的運算需求；Sisyphus Labs 的 OmO 與 Doriterm 是執行 agent 的工具。若把定義放寬，這一類會更大。

## Agent 驅動的應用：取代一整個部門或事務所

7 家中有 4 家的 YC 頁把產品描述成取代一個外包單位或職位：

| 公司 | 取代的對象（依 YC 頁用語） | 產業 |
|---|---|---|
| Melso | 會計與稅務事務所 | 會計 |
| LinkLane | 貨運經紀商 | 物流 |
| Rote | 汽車鈑金廠的「保險部門」 | 保險理賠 |
| Render | 行銷長（CMO） | 行銷 |

另外三家：Care GP（替基層診所跑營運）、Asterline（用 agent 做量化研究）、Sisyphus Labs（替使用者完成整件工作的 Dori）。

**編輯推論：** 這些公司賣的是「做完的工作」而不是軟體，定價對標的是事務所或人力，而非 SaaS 席位。共同的風險是錯誤成本由公司承擔——Melso 用確定性引擎算稅、由專業人員申報，就是一種回應。

## 跨公司重複出現的模式（編輯推論）

以下計數只來自 17 篇完整拆解（另 17 家只讀了 YC 頁，資訊較少，不納入），沒提到不代表沒有。

1. **產品的第一個使用者是 agent。** 5/17 家公開提供給 agent 直接使用的介面：Tesser（給 coding agent 的 skill 檔）、Pancake（給 agent 的安裝說明）、AgentWeb（可呼叫的網站動作）、Sisyphus Labs（OmO）、Melso（MCP 連接）。Melso 是應用而非基礎設施，卻也提供 MCP——「讓 agent 能接上」正在變成一般產品的配備。
2. **驗證 agent 的產出。** 4/17 家把「結果是否正確」做成產品的一部分：AgentWeb（執行收據）、Sisyphus Labs（檢查後才回報）、Luminary（交付驗收）、Melso（數字交給確定性引擎，不讓模型做算術）。
3. **保存並重用狀態。** 5/17 家的核心是讓 agent 不必每次從零開始：Tesser（環境 snapshot）、AgentWeb（網站動作地圖）、Pancake（統一資料）、Luminary（組織記憶）、Sisyphus Labs（記住過去決定）。

**可用性 ≠ 採用度。** 採用數字都是公司宣稱、未經驗證：Pancake「390+ 家公司信任」、OmO「7 萬 GitHub 星、380 萬次下載」、Lucebox「2.9K GitHub 星、9.5 萬次 Hugging Face 下載」、Render「1,200+ 付費企業」、Melso「超過 1,000 家公司」。

## 限制

- 分類由單一編輯依公開描述判斷，未做第二人複核；邊界案例的影響見敏感度。
- 17 家只讀了 YC 頁（未讀官網），且部分頁面只有一句標語（如 Before Health、Colony、Opsis），分類信心較低。
- 資料差異：Care GP 的 YC 頁標 W27，但同頁創辦人簡介寫 S26（與 Risklytics 相同情況）；本報告以公司頁的批次為準。
- 公司描述可能在 2026-12-20 之後變動；W27 也還有公司尚未上線，屆時比例需重算。
- 沒有任何一家做過產品實測；所有功能均為公司宣稱。

## 下一步

1. **驗證最常出現的模式：** 「驗證 agent 產出」出現在 4 家，且三家的拆解已各自提出測試（[Sisyphus Labs](../batches/W27/sisyphus-labs.md)、[Melso](../batches/W27/melso.md)、[AgentWeb](../batches/W27/agentweb.md)），可合併為一組實驗：同一批任務比較「無驗證」「agent 自我檢查」「確定性規則檢查」三種流程的錯誤率與耗時。**狀態：proposed，未執行。**
2. **跨批次比較：** 用同一套分類規則評估 F26 或 S26，才能判斷「約五分之一」是 W27 的特徵還是長期趨勢。兩批的公司數與覆蓋率不同，比較時需各自註明分母。**已完成 F26：** [F26 vs W27](F26-vs-W27-agent-infra.md)。
3. **W27 新上線公司：** 目錄新增公司後重算，並保留本版作為 2026-12-20 的快照。

## 附錄：34 家分類明細

依據欄：「拆解」= 本 repo 的完整拆解；「YC 頁」= 只讀官方 YC 頁（2026-12-20）。

| 公司 | 分類 | 依據 | 一句話（依官方描述） |
|---|---|---|---|
| [AgentWeb](https://www.ycombinator.com/companies/agentweb) | 基礎設施 | 拆解 | 把網站操作變成 agent 可呼叫的動作 |
| [Tesser](https://www.ycombinator.com/companies/tesser) | 基礎設施 | 拆解 | 給 coding agent 的拋棄式雲端開發機 |
| [Pancake](https://www.ycombinator.com/companies/pancake) | 基礎設施（邊界） | 拆解 | 給 agent 用的 GTM 資料倉儲 |
| [Luminary](https://www.ycombinator.com/companies/luminary) | 基礎設施 | 拆解 | 組織記憶、agent 分派與交付驗收 |
| [Xulux](https://www.ycombinator.com/companies/xulux) | 基礎設施 | 拆解 | 測試開發工具在各 agent 環境中是否可用 |
| [Sisyphus Labs](https://www.ycombinator.com/companies/sisyphus-labs) | 應用（邊界） | 拆解 | Dori（super-agent）；另有 OmO／Doriterm 等執行工具 |
| [Melso](https://www.ycombinator.com/companies/melso) | 應用 | 拆解 | 自動駕駛的記帳、報稅與薪資事務所 |
| [Asterline](https://www.ycombinator.com/companies/asterline) | 應用 | 拆解 | 用 agent 做預測市場的量化研究 |
| [Care GP](https://www.ycombinator.com/companies/care-gp) | 應用 | YC 頁 | 用 agent 替基層診所跑營運 |
| [LinkLane](https://www.ycombinator.com/companies/linklane) | 應用 | YC 頁 | agent 驅動的貨運經紀 |
| [Rote](https://www.ycombinator.com/companies/rote) | 應用 | YC 頁 | 鈑金廠的 AI 保險理賠部門 |
| [Render](https://www.ycombinator.com/companies/render) | 應用（邊界） | YC 頁 | 自主執行行銷的 AI CMO |
| [Plyxl](https://www.ycombinator.com/companies/plyxl) | 其他 | 拆解 | 依工廠既有流程做客製營運軟體 |
| [Operon](https://www.ycombinator.com/companies/operon) | 其他 | 拆解 | 把工廠圖紙整理成可查詢的設備關係 |
| [Godpack](https://www.ycombinator.com/companies/godpack) | 其他 | 拆解 | 遊戲化購物 |
| [Infinilearn](https://www.ycombinator.com/companies/infinilearn) | 其他 | 拆解 | 把數學練習放進 RPG |
| [SPITA Labs](https://www.ycombinator.com/companies/spita-labs) | 其他 | 拆解 | 可軟體重配的模組化電路背板 |
| [Vibe Robotics](https://www.ycombinator.com/companies/vibe-robotics) | 其他 | 拆解 | 飯店房務機器人 |
| [Nuum Robotics](https://www.ycombinator.com/companies/nuum-robotics) | 其他 | 拆解 | 進入機械內部維護的蛇形機器人 |
| [Risklytics](https://www.ycombinator.com/companies/risklytics) | 其他 | 拆解 | 白話保險需求，交給持牌經紀人 |
| [calmea](https://www.ycombinator.com/companies/calmea) | 其他 | 拆解 | 給床墊廠商的睡眠感測模組 |
| [Before Health](https://www.ycombinator.com/companies/before-health) | 其他 | YC 頁 | 「最後一個穿戴裝置」（頁面只有標語） |
| [Colony](https://www.ycombinator.com/companies/colony) | 其他 | YC 頁 | 長程無人機資料蒐集網路 |
| [DataNode](https://www.ycombinator.com/companies/datanode) | 其他 | YC 頁 | 大宗商品市場的量化基礎模型 |
| [Fluid](https://www.ycombinator.com/companies/fluid) | 其他（邊界） | YC 頁 | 給 AI 工作負載的可攜、有狀態運算 |
| [HIRO Industries](https://www.ycombinator.com/companies/hiro-industries) | 其他 | YC 頁 | 遙控結合 AI 的雙臂工作機器人 |
| [Jog](https://www.ycombinator.com/companies/jog) | 其他（邊界） | YC 頁 | 更便宜的 GitHub Actions CI |
| [ProtoFlow AI](https://www.ycombinator.com/companies/protoflow-ai) | 其他（邊界） | YC 頁 | AI 原生 PCB 設計工具 |
| [Rook Space](https://www.ycombinator.com/companies/rook-space) | 其他 | YC 頁 | 衛星雷射下行通訊 |
| [Lucebox](https://www.ycombinator.com/companies/lucebox) | 其他（邊界） | YC 頁 | 可跑 coding agent 的本地推論工作站 |
| [Sculpta](https://www.ycombinator.com/companies/sculpta) | 其他（邊界） | YC 頁 | 給生物 AI 的訓練資料 |
| [Phase Robotics](https://www.ycombinator.com/companies/phase-robotics) | 其他 | YC 頁 | 機器手用的小型精密致動器 |
| [Brookset](https://www.ycombinator.com/companies/brookset) | 其他 | YC 頁 | 企業在受監管交易所的避險基礎設施 |
| [Opsis](https://www.ycombinator.com/companies/opsis) | 未知 | YC 頁 | 「Autocomplete. Everything.」（頁面只有標語） |
