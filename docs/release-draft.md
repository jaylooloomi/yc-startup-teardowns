# 發布草稿｜Release draft

> 這是草稿，尚未套用到 GitHub。repo 目前沒有版本檔與 tag，因此版本號留待主人決定。

## GitHub description（一句）

**English（建議用於 repo 描述）**

> Turn Y Combinator companies into product teardowns and falsifiable experiments for founders and AI agents.

**中文對照（參考用）**

> 把 YC 新創拆成產品分析與可被推翻的實驗，給創業者與 AI Agent 找點子用。

## Topics（9 個）

`yc` · `y-combinator` · `startup-teardown` · `product-analysis` · `competitive-analysis` · `startup-ideas` · `ai-agents` · `agent-skills` · `claude-code`

> `claude-code` 依據 `skills/product-teardown/SKILL.md` 的格式而列；實際是否由 Claude Code 載入，尚未測試。若不確定，可以移除。

## Release notes（中文草稿）

### 版本號：待主人決定（建議 `v0.1.0`，首次發布）

### 重點

- **README 改版**：英文 `README.md` 與繁體中文 `README.zh-TW.md` 互相連結，依 i-want-to-sleep 的結構整理：使用情境、安裝、使用方式、實測紀錄、運作方式、相容性、專案內容、FAQ、限制、貢獻與授權。
- **badge 統一**：授權、平台、Python 版本、Claude Code skill、測試數、語言切換，皆為 shields.io 靜態 flat 樣式。
- **新增流程圖**：`docs/images/usage-flow.svg` 說明「找來源 → 讀證據 → 寫拆解 → 設計測試」。
- **沿用 hero 圖**：`docs/images/yc-teardowns-hero.png` 未重新產生。

### 已驗證

- `python -m unittest discover -s tests`：42 項測試全部通過（本機 Python 3.14.2，Windows）。

### 尚未有的

- 沒有任何實驗被執行過。17 筆實驗紀錄皆為 `proposed`。
- 名單索引是 2026-12-14 的快照，不保證完整或即時。
- 目前只有 2027 冬季班有拆解（17 篇）。

### 已知限制

- macOS 未測試。
- 拆解與實驗的結論尚未由使用者驗證。

## 發布前待確認

1. 版本號與是否打 tag。
2. `claude-code` topic 是否保留。
3. 英文 description 是否採用，或改用中文。
4. hero 圖沒有「前後對比」與吉祥物的分格設計，目前沿用既有插圖。是否需要另外製作？
