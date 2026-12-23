<h1 align="center">YC 新創拆解</h1>

<p align="center">
  <b>想不到要做什麼？讓 Agent 拆解一家 YC 新創，把其中一個決策變成可以驗證的點子。</b>
</p>

<p align="center">
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-blue" alt="license MIT"></a>
  <img src="https://img.shields.io/badge/platform-Windows%20%7C%20Linux-lightgrey" alt="platform Windows | Linux">
  <img src="https://img.shields.io/badge/Python-3.12-3776AB" alt="Python 3.12">
  <a href="skills/product-teardown/SKILL.md"><img src="https://img.shields.io/badge/Claude%20Code-skill-D97757" alt="Claude Code skill"></a>
  <a href="tests"><img src="https://img.shields.io/badge/tests-89%20passing-brightgreen" alt="tests 89 passing"></a>
  <a href="README.md"><img src="https://img.shields.io/badge/lang-English-green" alt="English"></a>
</p>

<p align="center"><img src="docs/images/yc-teardowns-hero.png" alt="深藍背景的插圖：左邊是一疊新創證據卡片，上面有火箭、成長圖表與雲朵圖示，底下是藍圖；中間是一個拿放大鏡的友善機器人；中央是疊起來的彩色層板（齒輪、連結、勾號）；右邊是發光的燈泡，下方是兩台螢幕與擺著燒瓶和圖表的實驗桌。箭頭表示從證據、分析到測試點子的流程。" width="900"></p>

<p align="center"><a href="https://cdn.jsdelivr.net/gh/jaylooloomi/yc-startup-teardowns@main/docs/media/yc-teardowns-intro-zh-TW.mp4"><img src="docs/media/yc-teardowns-demo-zh-TW.gif" width="720" alt="動態示範：創業選題室切換技能條件，左邊的機會排名立即重排；點選另一個題目，右側換成它的分數與內容。"></a><br><sub>▶ 點圖看有配樂的完整影片</sub></p>

## 使用情境

| 情境 | 做法 | 為什麼適合 |
|---|---|---|
| 💡 **找點子** | 請 Agent 拆解 `W27` 批次中的一家公司 | 每篇拆解都會列出功能特徵，並附上可執行的測試，不只是摘要 |
| 🔍 **競品或模式研究** | 用 `find_source.py --catalog` 查批次名單 | 提供附日期的公司名單和官方連結，方便查核 |
| 📊 **追蹤批次趨勢** | 閱讀 [`reports/`](reports/) 的報告 | 每份報告都註明分母與抽樣規則 |
| 🧪 **動工前驗證假設** | 打開 [實驗紀錄](experiments/) 並執行 | 假設、基準與門檻在執行前就定好 |

## 安裝

**需求：** Python 3.12 以上與 Git。工具只使用 Python 標準函式庫，不需要 `pip install`。

```sh
git clone https://github.com/jaylooloomi/yc-startup-teardowns.git
cd yc-startup-teardowns
python tools/find_source.py --list-batches
```

如果最後一行印出包含批次名稱與數量的 JSON，代表環境已就緒。

![終端機執行 python tools/find_source.py --list-batches 的輸出：一個 JSON 物件，包含 schema_version、as_of 2026-12-14、total 6417，以及 batches 清單，第一筆是 W27（2027 冬季班），count 為 30。](docs/images/cli-list-batches.png)

## 使用方式

```sh
python tools/find_source.py --list-batches            # 批次名稱、路徑與數量
python tools/find_source.py --batch W27 --catalog     # 2027 冬季班的公司名單（附日期）
python tools/find_source.py plyxl --batch W27         # 單一公司，附官方 source_url
python tools/find_source.py --batch F26 --catalog     # 2026 秋季班名單
```

輸出為 JSON（標準輸出）。批次名稱錯誤時以非零代碼結束。查詢在本機執行，不會連上 YC 網頁。

![終端機執行 python tools/find_source.py --batch W27 --catalog 的輸出：開頭的 JSON 欄位，包含 source_dates、indexed_count 34，以及第一筆 AgentWeb 與其 ycombinator.com 的 source_url。](docs/images/cli-w27-lookup.png)

給 Agent 使用時，先讀 [AGENTS.md](AGENTS.md)，再載入[產品拆解 Skill](skills/product-teardown/SKILL.md)。Skill 要求 Agent 把每個重要陳述標示為 **observed（來源所示）**、**claimed（公司宣稱）**、**inferred（推論）** 或 **unknown（未知）**。

## Agent 工具（CLI 與 MCP）

除了查詢，`tools/yc.py` 還能離線執行研究、點子與企劃指令。完整列表見 [Agent 工作流程指南](docs/agent-workflows.md)。

<!-- agent-stats --> catalog 6417 · reviewed 9 · taiwan 68 · coverage 3189 · sample 680 · demand 101 · topics 100 · teardowns 17 · W27 union 34

- [Agent 指南](llms.txt) · [創業選題室](docs/index.html) — 下載單一 HTML 檔後直接用瀏覽器開啟。
- [創業者情境與 CLI 範例](docs/agent-workflows.md) — `python tools/yc.py plan docs/founder-example.json --top 10`
- [金融、創辦人適配、變動追蹤與評估](docs/agent-workflows.md) · [範例輪廓](docs/founder-personalized.json)
- [搜尋痛點、延伸點子，並跨 24 個領域移植工作方式](docs/agent-workflows.md) · `python tools/yc.py ideas "hotel handover" --top 5`
- [公開討論、點子去重與反證測試](reports/demand.md) · `python tools/yc.py review "客服工單分流"`
- [每日靈感報告、本機向量檢索與 AI 點子生成](docs/agent-workflows.md) · `python tools/yc.py daily`
- [公開討論、私人收藏、評分與 PRD 下載](docs/agent-workflows.md) · [PRD](reports/prd-example.md)
- [從點子到原型與驗證（P28–P34）](docs/agent-workflows.md#p28-本機-ai-直接生成-prd) · `python tools/brief.py --help` · `python tools/decision.py --help`
- [生成創業企劃書](docs/agent-workflows.md#p37-整合企劃書) · [範例](reports/venture-example.md) · `python tools/venture.py --help`

[創業機會自動評分](docs/opportunities.md) 也可作為獨立報告使用。

![創業選題室（Idea studio）的網頁畫面：標題「下一個值得驗證的點子」，左側是「我的條件」表單（預算、開發週數、技能、客群、題目與產業經驗），右側是依條件排序的機會清單，第一名為「房務交班清單」，分數 81.06。](docs/images/idea-studio-zh-TW.png)

## 實測紀錄

以下是截至 2026-12-20 repo 實際執行過的內容，不是任何新創產品的實測成效。

- **測試：** 執行 `python -m unittest discover -s tests`，89 項全部通過（本機 Python 3.14.2，Windows）。
- **拆解：** 目前有 17 篇公司拆解，全部來自 2027 冬季班，位於 [`batches/W27/`](batches/W27/)。
- **實驗：** [`experiments/`](experiments/) 內有 1 個已備妥的實驗（Plyxl，單一工單記錄）。`data/index.json` 中 17 篇拆解的 `experiment_status` 皆為 `proposed`（提案）。**全部尚未執行**，因此沒有任何實驗結果可以宣稱。
- **名單索引：** 2026-12-14 快照收錄 6,417 筆不重複紀錄（2005 至 2027），其中 2026 各班 854 家。這些是快照數字，不代表即時完整。

## 為什麼做這個

多數新創名單只告訴你「誰在哪一班」，很少說明「他們做了什麼值得借鏡的事」，也很少說明「怎麼知道它有沒有效」。這個 repo 以單一公司為起點，把來源說了什麼和自己推論了什麼分開，最後留下一個可能失敗的測試。

## 運作方式

![四個步驟：用 find_source.py 找官方來源、閱讀證據並標記每個陳述、用產品拆解 Skill 寫出拆解、設計可被推翻的測試；測試在附日期的執行紀錄寫入前都維持 proposed。](docs/images/usage-flow.svg)

1. **找來源。** `find_source.py` 在本機目錄中查到公司，回傳官方 YC 連結。
2. **讀證據。** 只有需要最新證據時才打開原文，並替每個陳述加上標記。
3. **寫拆解。** Skill 涵蓋功能特徵、優點、取捨與設計模式。拆解存放在 [`batches/`](batches/)。
4. **設計測試。** 測試包含假設、基準與門檻，且在執行前寫好。在有人執行並把結果寫入 [`experiments/`](experiments/) 之前，它都維持 `proposed`。

## 搭配使用

- **會讀取 [AGENTS.md](AGENTS.md) 的 AI 程式助理。** Skill 檔採用 Claude Code 的 `SKILL.md` 格式。其他 Agent 尚未測試。
- **試算表與筆記本。** 名單索引是純 JSON，研究工具輸出 CSV 與 Markdown。

## 相容性

| 項目 | 狀態 |
|---|---|
| Python | CI 使用 3.12；本機測試使用 3.14.2 |
| 作業系統 | Windows（本機測試）；Linux（CI 使用 `ubuntu-latest`） |
| 相依套件 | 僅 Python 標準函式庫 |

## 專案內容

| 路徑 | 用途 |
|---|---|
| `data/catalog/` | 公司與班別的機器可讀索引，附來源連結。 |
| `sources/yc/` | 逐頁核對過的官方來源連結與出處紀錄。 |
| `batches/`、`data/index.json` | 原始拆解與其索引。 |
| `reports/` | 批次趨勢報告，註明分母，例如 [W27 Agent 基礎設施](reports/W27-agent-infra.md)。 |
| `skills/` | 可重用的分析：產品切入點、功能特徵、優點、模式與可行性。 |
| `experiments/` | 可驗證的假設與證據。提案不等於結果。 |
| `tools/`、`tests/` | 本機查詢、匯入與驗證工具。 |
| `tools/yc.py` | 離線研究、點子、企劃與 PRD 的單一 CLI。見 [Agent 工作流程](docs/agent-workflows.md)。 |
| `docs/` | [架構](docs/architecture.md)、[研究工具](docs/research.md)、[創業機會評分](docs/opportunities.md)、[路線圖](docs/roadmap.md)。 |

驗證指令：

```sh
python -m unittest discover -s tests
python tools/check_consistency.py
```

## 常見問題

**這跟 Y Combinator 有關嗎？**
沒有。這是獨立的研究專案。它連結到 YC 官方頁面，但不鏡像頁面或其圖片。

**會爬 YC 網站嗎？**
查詢指令只讀取本機檔案。repo 不做批次爬取，也不鏡像 YC 頁面。

**公司名單是完整的嗎？**
不是。名單索引是附日期的快照，收錄的是先前已索引的公開目錄紀錄，不保證完整或最新。

**拆解能證明這家公司的產品有效嗎？**
不能。拆解描述的是來源說了什麼，以及可以推論什麼。公司宣稱會另外標記，而且 repo 內的結論尚未經過使用者驗證。

**結果在哪裡？**
目前還沒有。唯一備妥的實驗（Plyxl）與 17 筆 `experiment_status` 都還是 `proposed`。只有附日期的執行才會寫入結果。

## 限制

- 名單索引反映 2026-12-14 的快照，之後新增、移除或變動的公司不會反映在內。
- 目前只有 2027 冬季班有拆解。
- 逐一查核的來源清單是另一組較小的集合。
- 實驗都是提案，尚未執行。
- 批次趨勢報告依各報告所載的抽樣規則，部分分類仍待第二人複核。

## 貢獻

目前還沒有獨立的貢獻指南。送出 pull request 前，請：

1. 執行 `python -m unittest discover -s tests` 與 `python tools/check_consistency.py`。
2. 新證據放在 `sources/`，拆解放在 `batches/`，測試紀錄放在 `experiments/`。
3. 不要用重新匯入的資料覆蓋既有研究，也不要加入私人資料。

完整工作規則見 [AGENTS.md](AGENTS.md)。

## 授權

MIT 授權：可自由使用、修改與商用，只要附上作者與來源連結即可。

詳見 [LICENSE](LICENSE)。作者：jaylooloomi · 倉庫：https://github.com/jaylooloomi/yc-startup-teardowns
