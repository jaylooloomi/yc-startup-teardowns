# S26、F26、W27 的 Agent 基礎設施比較

截至 2026-12-20。**三批資料不足以支持基礎設施占比持續上升或下降。** 先前關注的訓練資料／RL 環境在 F26 樣本占比最高，但 S26 只抽到兩家，還不能判定 F26 是高峰。

## 觀察與分類推論

| 指標 | S26 抽樣 34/226 | F26 抽樣 68/239 | W27 公開名單 34/34 |
|---|---:|---:|---:|
| 基礎設施 | 4（12%） | 13（19%） | 5（15%） |
| 應用 | 11（32%） | 24（35%） | 7（21%） |
| 兩類合計 | 15（44%） | 37（54%） | 12（35%） |
| 其他 | 19（56%） | 31（46%） | 21（62%） |
| 未知 | 0 | 0 | 1（3%） |
| 其他中的訓練資料／RL 環境 | 2（6%） | 8（12%） | 1（3%） |
| 嚴格基礎設施 | 1（3%） | 10（15%） | 4（12%） |
| 嚴格兩類合計 | 9（26%） | 23（34%） | 9（26%） |

百分比均以各欄全部公司為分母。嚴格口徑只從分子扣除邊界案例。沿用 F26 的 Wilson 95% 區間中心與有限母體校正半寬，S26 基礎設施約 6%–26%，訓練端約 2%–18%。兩者都涵蓋另外兩批的點估計。區間只反映抽樣誤差，無法證明各批相等。

- **基礎設施對定義敏感。** S26 只有 Codag 明確提供執行時閘道。另三家分別協助建立 agent、替換模型和測試硬體。Duet Machines 納入的理由是它替客戶驗證和部署 agent 專用模型。若只視作模型供應商，基礎設施降為 3/34。
- **訓練端的判準是對外供應的產品。** Magma 把執行紀錄轉成訓練環境，Olam Labs 提供模擬環境。Duet Machines 交付部署後的模型，Riften 描述研究方向，兩者均未計入訓練端。
- **應用的判準是代辦工作。** Derya、Florin 描述自主執行，Atlas Discovery 把研究 agent 用於自營製藥，三者列邊界。只有流程自動化或 AI 品牌描述時保守歸其他。實際自主程度、採用率和成效未知。

## 方法與限制

從 [S26 名單](../data/catalog/S26.json)（2026-12-14 快照）按唯一 slug 排序，以 `random.Random(2026122028).sample(sorted(slugs), 34)` 無放回抽樣，每家公司一次。2026-12-20 逐頁核對下列 34 個 YC 連結，均標示 Summer 2026。批次標示為觀察，產品描述為公司主張，分類為編輯推論。

沿用 [F26 比較報告的六條規則與兩批樣本](F26-vs-W27-agent-infra.md)及 [W27 第二版](W27-agent-infra.md) 的既有數據。W27 僅涵蓋 12 月 19 日已公開者，半數有完整拆解。各批公開時間和證據深度不同，頁面可能已更新，無法還原入選當時的產品。S26 有 14 家邊界案例，尚未獨立複核。

**提議，尚未執行。** 第二位編輯在一週內只看相同來源，盲評三批 136 家。以現有四分類為基準，預設每批一致率至少 85%，並要求基礎設施判定分歧每批不超過 5 個百分點（分歧家數除以該批評估數）。保留原判與分歧明細，未達標先修訂規則再評估趨勢。

## S26 抽樣明細

| YC 公司頁 | 推論分類 | 公司主張摘要與判斷依據 |
|---|---|---|
| [Erinys](https://www.ycombinator.com/companies/erinys) | 其他 | 律所後台服務 |
| [Derya](https://www.ycombinator.com/companies/derya) | 應用（邊界） | 自主採購、出貨與追蹤 |
| [screenpipe](https://www.ycombinator.com/companies/screenpipe) | 基礎設施（邊界） | 從工作紀錄建立企業 agent |
| [Shiraz AI](https://www.ycombinator.com/companies/shiraz-ai) | 其他 | 製造機器人 |
| [Parasma](https://www.ycombinator.com/companies/parasma) | 其他（邊界） | 生物運算 |
| [Magma](https://www.ycombinator.com/companies/magma) | 其他（邊界） | 將 agent 軌跡轉成訓練環境 |
| [Prescience, Inc.](https://www.ycombinator.com/companies/prescience-inc) | 其他 | 員工醫保 |
| [Olam Labs](https://www.ycombinator.com/companies/olam-labs) | 其他（邊界） | 模型訓練模擬環境 |
| [Evergrove](https://www.ycombinator.com/companies/evergrove) | 應用 | 工傷醫療語音 agent |
| [Peer](https://www.ycombinator.com/companies/peer) | 其他（邊界） | 貨運媒合，創辦人經歷不足以確認現有產品自主性 |
| [WonderTx](https://www.ycombinator.com/companies/wondertx) | 其他 | 藥物發現 |
| [Riften](https://www.ycombinator.com/companies/riften) | 其他（邊界） | 模型研究與評估，未確認對外供應訓練環境 |
| [Osmaura](https://www.ycombinator.com/companies/osmaura) | 應用 | 律所獲客 agent |
| [Atlia](https://www.ycombinator.com/companies/atlia) | 應用 | 短租代管 agent |
| [Neuromorphic](https://www.ycombinator.com/companies/neuromorphic) | 其他 | 實驗室機器人 |
| [Duet Machines](https://www.ycombinator.com/companies/duet-machines) | 基礎設施（邊界） | 用客戶 agent 流量微調、驗證並部署替代模型 |
| [Florin](https://www.ycombinator.com/companies/florin) | 應用（邊界） | 自主查證風險與核保 |
| [OS3](https://www.ycombinator.com/companies/os3) | 其他 | 人形機器人 |
| [Rapidfolio](https://www.ycombinator.com/companies/rapidfolio) | 其他（邊界） | 銀行流程自動化，自主決策程度不明 |
| [Lamb Labs](https://www.ycombinator.com/companies/lamb-labs) | 其他（邊界） | 模型專用晶片 |
| [Ethos Space Resources](https://www.ycombinator.com/companies/ethos-space-resources) | 其他 | 月球製矽 |
| [Skymerse](https://www.ycombinator.com/companies/skymerse) | 其他（邊界） | 飛航決策支援 |
| [Atlas Discovery](https://www.ycombinator.com/companies/atlas-discovery) | 應用（邊界） | 自主研究 agent 支援自營製藥 |
| [Hop Aero](https://www.ycombinator.com/companies/hop-aero) | 其他 | 貨運火箭 |
| [Audun](https://www.ycombinator.com/companies/audun) | 應用 | 催收與協商 agent |
| [Shielded](https://www.ycombinator.com/companies/shielded) | 其他 | 供應鏈避險 |
| [Isengard Industries Inc](https://www.ycombinator.com/companies/isengard-industries-inc) | 其他 | 防禦硬體 |
| [Levocred AI](https://www.ycombinator.com/companies/levocred-ai) | 應用 | 信貸文件分析 agent |
| [Marble](https://www.ycombinator.com/companies/joinmarble) | 應用 | 餐廳採購與對帳 agent |
| [Synapse Semiconductor](https://www.ycombinator.com/companies/synapse-semiconductor) | 其他 | 視覺運算晶片 |
| [TovenAI](https://www.ycombinator.com/companies/tovenai) | 應用 | 交易合規 agent |
| [Codag](https://www.ycombinator.com/companies/codag) | 基礎設施 | agent 工具呼叫與權限閘道 |
| [Hilstart](https://www.ycombinator.com/companies/hilstart) | 基礎設施（邊界） | 供 agent 使用的實體硬體測試工具 |
| [Axelrod](https://www.ycombinator.com/companies/axelrod) | 應用 | 飯店營運 agent |
