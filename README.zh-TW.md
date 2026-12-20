# YC 新創拆解｜給 Agent 用的研究工具

[P41–P43 · CLI / MCP](docs/agent-workflows.md) · `python tools/yc.py startup "台灣小型旅館" --full --top 3`

<!-- agent-stats --> catalog 6417 · reviewed 9 · taiwan 68 · coverage 3189 · sample 680 · demand 101 · topics 100 · teardowns 17 · W27 union 34

[Agent 指南](llms.txt) · [創業選題室](docs/index.html) — 下載單一 HTML 檔後直接用瀏覽器開啟。

**想不到要做什麼？讓 Agent 拆解一家 YC 新創，把值得借的做法變成一個可驗證的新點子。**

[English](README.md) · [繁體中文](README.zh-TW.md)

[![Agent Skills](https://img.shields.io/badge/Agent-Skills-5542c6)](skills/product-teardown/SKILL.md) [![JSON catalog](https://img.shields.io/badge/Catalog-JSON-177a5f)](data/catalog/index.json) [![2027 Winter](https://img.shields.io/badge/2027-Winter-e86525)](data/catalog/W27.json) [![2026 cohorts](https://img.shields.io/badge/Cohorts-2026-3b6ac5)](#2026)

![把新創資料拆成產品特徵，再轉成可驗證的實驗](docs/images/yc-teardowns-hero.png)

[公司分類規範與資料](docs/company-classification.md) · [研究工具與互動式總覽](docs/research.md) · [創業機會自動評分](docs/opportunities.md)

## Agent 快速開始

先讀 [AGENTS.md](AGENTS.md) 和[產品拆解 Skill](skills/product-teardown/SKILL.md)。下面指令在本機輸出 JSON，不會連上 YC 網站批次抓取。

```sh
python tools/find_source.py --list-batches
python tools/find_source.py --batch W27 --catalog
python tools/find_source.py plyxl --batch W27
python tools/find_source.py --batch F26 --catalog
```

查到公司後，從輸出的 YC 官方連結看原文。分析時分清楚「來源說了什麼」「我們推論什麼」「要怎麼驗證」。歷史索引不等於逐家查核，提出實驗也不等於實驗通過。

### 2027

[2027 冬季班索引](data/catalog/W27.json)在 2026 年 12 月 14 日的歷史快照收錄 30 家；[逐家查核清單](sources/yc/W27/manifest.json)另外標註已核對的公司。拆解範例：[Plyxl](batches/W27/plyxl.md)、[Operon](batches/W27/operon.md)、[AgentWeb](batches/W27/agentweb.md)。

### 2026

同一快照收錄 854 家：[秋季](data/catalog/F26.json) · [夏季](data/catalog/S26.json) · [春季](data/catalog/SP26.json) · [冬季](data/catalog/W26.json)。歷屆索引涵蓋 2005–2027 年，共 6,417 筆不重複公司紀錄；這是快照數字，不代表官方當下完整名單。

## 專案目錄

| 路徑 | 用途 |
| --- | --- |
| `data/catalog/` | 公司和班別的機器可讀索引、來源連結 |
| `sources/yc/` | 逐頁核對過的官方來源與查核紀錄 |
| `batches/`、`data/index.json` | 自寫的公司拆解及文章索引 |
| `skills/` | 可重用的切入點、功能特徵、優點、趨勢與可行性分析 |
| `experiments/` | 可驗證的假設和結果，提案與實測分開 |
| `tools/`、`tests/` | Agent 可呼叫的查詢、匯入與驗證工具 |

本專案是獨立研究，與 Y Combinator 無隸屬關係。只連回官方原文，不在這裡鏡像官方網頁或圖片。

## 授權

MIT 授權：可自由使用、修改與商用，只要附上作者與來源連結即可。

詳見 [LICENSE](LICENSE)。作者：jaylooloomi · 倉庫：https://github.com/jaylooloomi/yc-startup-teardowns

[Founder scenarios and CLI examples](docs/agent-workflows.md) — `python tools/yc.py plan docs/founder-example.json --top 10`

[P9–P12 · Finance, founder fit, change tracking and evaluation](docs/agent-workflows.md) · [Example profile](docs/founder-personalized.json)

[搜尋痛點、延伸 500 個提案、跨 24 個領域移植工作方式](docs/agent-workflows.md) · `python tools/yc.py ideas "hotel handover" --top 5`

[公開討論、點子去重與反證測試](reports/demand.md) · `python tools/yc.py review "客服工單分流"`

[每日靈感報告、本機向量檢索與 AI 點子生成](docs/agent-workflows.md) · `python tools/yc.py daily`

[公開討論、私人收藏、評分與 PRD 下載](docs/agent-workflows.md) · [PRD](reports/prd-example.md)
