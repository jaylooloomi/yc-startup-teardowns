# S26、F26、W27 的 Agent 基礎設施比較

第二版 · 2026-12-20 · S26 由 34 家擴至 68 家

**S26 與 F26 的訓練資料／RL 環境公司只差一家。** 第一版觀察到的 6% 對 12%，擴樣後變成 10% 對 12%。W27 公開名單為 3%。現有資料不足以判定 F26 是高峰，也看不出 Agent 基礎設施占比持續上升或下降。

## 觀察與分類推論

| 指標 | S26 第一組 | S26 第二組 | S26 合計 68/226 | F26 抽樣 68/239 | W27 公開名單 34/34 |
|---|---:|---:|---:|---:|---:|
| 基礎設施 | 4 | 3 | 7（10%） | 13（19%） | 5（15%） |
| 應用 | 11 | 8 | 19（28%） | 24（35%） | 7（21%） |
| 兩類合計 | 15 | 11 | 26（38%） | 37（54%） | 12（35%） |
| 其他 | 19 | 23 | 42（62%） | 31（46%） | 21（62%） |
| 未知 | 0 | 0 | 0 | 0 | 1（3%） |
| 其他中的訓練資料／RL 環境 | 2 | 5 | 7（10%） | 8（12%） | 1（3%） |
| 嚴格基礎設施 | 1 | 1 | 2（3%） | 10（15%） | 4（12%） |
| 嚴格兩類合計 | 9 | 6 | 15（22%） | 23（34%） | 9（26%） |
| 邊界案例 | 14 | 16 | 30（44%） | 29（43%） | 8（24%） |

兩組各 34 家。嚴格口徑只從分子扣除邊界案例。沿用 F26 的 Wilson 95% 區間中心與有限母體校正半寬，S26 基礎設施與訓練端各約 6%–19%，應用約 20%–38%，兩類合計約 29%–48%。這些區間只反映 S26 抽樣誤差，不能直接用來檢定兩個抽樣批次的差異。

### 擴樣改變了哪些判斷

- **訓練端。** 第一組有 Magma、Olam Labs。第二組新增 Standard Machines、Enact、Petrarch 的 RL 環境，以及 6thSense、Datoric 的訓練資料。CoArena 提供盲評基準，Tokenless 檢查評測與環境缺陷，均歸其他。若將 CoArena 的評測回饋也視為訓練資料，S26 就與 F26 同為 8/68。
- **基礎設施。** 第二組的 Pango 讓客戶建立 agent，與第一組的 Codag 同列嚴格口徑。Orikata Bio 的共享工作台、HyperProbe 的除錯 SDK 都兼具應用或人工作業用途，與第一組的 screenpipe、Duet Machines、Hilstart 同列邊界。Prized 提到 coding agent 可使用通用開發機，依 Lucebox 的判準歸其他。
- **應用。** Zaplar 與 Axelrod 都主張自主經營飯店。Pango 同樣涉及營運，但客戶自行建立 agent，因而歸基礎設施。這項區別取決於客戶買到的是建置工具或代辦服務。實際採用率、成效與自主程度未知。

## 方法與限制

從 [S26 名單](../data/catalog/S26.json)（2026-12-14 快照）按唯一 slug 排序，每家公司一次。第一組保留原樣，第二組從剩餘 192 家無放回抽樣。2026-12-20 逐頁核對兩組共 68 個 YC 連結，均標示 Summer 2026。批次標示為觀察，產品描述為公司主張，分類為編輯推論。

```python
import random
first = random.Random(2026122028).sample(sorted(slugs), 34)
rest = sorted(set(slugs) - set(first))
second = random.Random(2026122029).sample(rest, 34)
```

沿用 [F26 比較報告的六條規則與兩批樣本](F26-vs-W27-agent-infra.md)及 [W27 第二版](W27-agent-infra.md) 的既有數據。W27 僅涵蓋 12 月 19 日已公開者，半數有完整拆解。各批公開時間和證據深度不同，頁面可能已更新，無法還原入選當時的產品。S26 有 30 家邊界案例，尚未獨立複核。

**提議，尚未執行。** 第二位編輯在一週內只看相同來源，盲評三批 170 家。以現有四分類為基準，預設每批一致率至少 85%，並要求基礎設施判定分歧每批不超過 5 個百分點（分歧家數除以該批評估數）。保留原判與分歧明細，未達標先修訂規則再評估趨勢。

## S26 第一組抽樣明細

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

## S26 第二組抽樣明細

| YC 公司頁 | 推論分類 | 公司主張摘要與判斷依據 |
|---|---|---|
| [Alloovium](https://www.ycombinator.com/companies/alloovium) | 其他 | 營建文件查詢 |
| [Ultrasonium](https://www.ycombinator.com/companies/ultrasonium) | 其他 | 金屬製造 |
| [Orikata Bio PBC](https://www.ycombinator.com/companies/orikata-bio-pbc) | 基礎設施（邊界） | 人與 agent 共用的科研工作台 |
| [Radley](https://www.ycombinator.com/companies/radley) | 應用（邊界） | 用 agent 重建放射科服務，執行範圍未明 |
| [Pango](https://www.ycombinator.com/companies/pango) | 基礎設施 | 讓商家建立物流與退貨 agent |
| [Mentlio](https://www.ycombinator.com/companies/mentlio) | 其他（邊界） | AI 編程成本分析與路由，未限定 agent |
| [Callbook AI](https://www.ycombinator.com/companies/callbook-ai) | 應用（邊界） | AI 自行聯絡與協商催收 |
| [Assemble](https://www.ycombinator.com/companies/assemble) | 應用 | 企業 IT agent 開發及驗證變更 |
| [OpenVector](https://www.ycombinator.com/companies/openvector) | 應用 | 偵測影像事件後操作電腦處理 |
| [Zomma](https://www.ycombinator.com/companies/zomma) | 應用 | 金融電腦操作 agent |
| [Standard Machines](https://www.ycombinator.com/companies/standard-machines) | 其他（邊界） | 晶片設計 RL 環境 |
| [CoArena](https://www.ycombinator.com/companies/coarena) | 其他（邊界） | 電腦操作 agent 盲評基準 |
| [RonanRx Inc.](https://www.ycombinator.com/companies/ronanrx-inc) | 其他 | 個人化藥品 |
| [IMPACT Drones](https://www.ycombinator.com/companies/impact-drones) | 其他 | 民用設施防空 |
| [Omanta](https://www.ycombinator.com/companies/omanta) | 其他 | 患者個人化研究服務 |
| [Trident](https://www.ycombinator.com/companies/trident) | 應用 | 自主資安評估服務 |
| [6thSense](https://www.ycombinator.com/companies/6thsense) | 其他（邊界） | 出售機器人訓練用觸覺資料 |
| [Prized](https://www.ycombinator.com/companies/prized) | 其他（邊界） | 通用雲端開發機，可供 coding agent 使用 |
| [Enact](https://www.ycombinator.com/companies/enact) | 其他（邊界） | 機器人模型的實境 RL 環境 |
| [Palette](https://www.ycombinator.com/companies/palette-2) | 其他（邊界） | 創意生成模型 |
| [Pluto](https://www.ycombinator.com/companies/talentpluto) | 應用（邊界） | 直接供個人使用的職涯 agent |
| [Vernius Systems, Inc.](https://www.ycombinator.com/companies/vernius-systems-inc) | 其他 | 防空雷達 |
| [Zaplar](https://www.ycombinator.com/companies/zaplar) | 應用 | 飯店自主營運系統 |
| [Aktoria Robotics](https://www.ycombinator.com/companies/aktoria-robotics) | 其他（邊界） | 機器人遠端操作與資料採集，未確認供應訓練集 |
| [TareBio](https://www.ycombinator.com/companies/tarebio) | 其他 | 疫苗開發 |
| [Lumeria](https://www.ycombinator.com/companies/lumeria) | 其他 | 皮膚監測 |
| [Neuron Industries](https://www.ycombinator.com/companies/neuron-industries) | 其他 | 工業控制器 |
| [Greypoint Industries](https://www.ycombinator.com/companies/greypoint-industries) | 其他 | 無人機群 |
| [Dipole Labs](https://www.ycombinator.com/companies/dipole-labs) | 其他 | AI 叢集光交換設備 |
| [Wondering](https://www.ycombinator.com/companies/wondering) | 其他 | 個人化課程生成 |
| [HyperProbe](https://www.ycombinator.com/companies/hyperprobe) | 基礎設施（邊界） | 供 agent 讀取執行狀態的除錯 SDK |
| [Datoric](https://www.ycombinator.com/companies/datoric) | 其他（邊界） | 實體 AI 訓練資料 |
| [Tokenless](https://www.ycombinator.com/companies/tokenless) | 其他（邊界） | 檢查 RL 環境與評測缺陷 |
| [Petrarch](https://www.ycombinator.com/companies/petrarch) | 其他（邊界） | 企業紀錄轉為 RL 任務與環境 |
