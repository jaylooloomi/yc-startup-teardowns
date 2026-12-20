# 從研究資料產生創業驗證計畫

在專案根目錄執行。一般查詢只需要 Python 3.12。MCP 安裝見 [AGENTS.md](../AGENTS.md)。

```sh
python tools/yc.py status
python tools/yc.py search "customer support" --fields slug,company --limit 5
python tools/yc.py company plyxl
python tools/yc.py compare plyxl operon
python tools/yc.py trends --year 2026
python tools/yc.py graph atlia
python tools/yc.py opportunities --market taiwan --solo
python tools/yc.py plan docs/founder-example.json --top 10
```

輸出 total 為篩選後總數，items 預設前十項。--offset 從 0 起算，--limit 上限 100。search 是字串比對，另支援 customer support 對應「客服」。未分類公司只有索引欄位。graph 可傳主題名稱或 slug，依主題查詢可看到候選公司，依 slug 查詢可看到推論客群與計價模式。關聯資料由 tools/agent_index.py 產生，痛點與角色假設維護在 tools/graph.py。

## 修改範例條件

複製 [範例](founder-example.json) 至私人目錄。market 僅支援 Taiwan，preferred_customer 支援 B2B、B2C、B2G 和 mixed。preferred_model 使用樣本已知 revenue_model 值。其餘為正整數。price_twd 是每帳戶每月收入假設，即使比較用量制也以月均計。目標帳戶數為 target_mrr_twd 除以 price_twd 後無條件進位，未扣成本與流失。

- 台灣權重加倍，單人再將 solo 加倍。採用[評分規則](opportunities.md)重算。優先分為重算分數的 80% 加上客群與模式兩項各 10 分乘各自的樣本符合率。未知未加分。參考公司有公開價格不能證明成交。
- 估計人日為 5 + 3 × (5 − ease) + 2 × (5 − solo)。現金情境為 3,000 加每人日 1,000 台幣，不含創辦人工資。排除超過預算或每人每週 5 工作日的方案。這些是假設，沒有成本實測。零筆表示沒有符合的主題。
- 30 天為人工輔助驗證期。references 列 YC 與已收錄的商業來源。台灣競品依已收錄的候選方案列示，未涵蓋的市場標為 unknown。沒有自動聯絡客戶或寫入實驗結果。

執行 `python tools/agent_index.py --check` 檢查索引與關聯資料是否同步。

## P9 每月財務情境

`python tools/yc.py finance docs/founder-example.json`。finance 為示例假設，刪除此區塊仍可 plan。CAC 為同期獲客支出除以新客數，單戶月毛利為月價減變動成本，簡單 CAC 回收月數未計流失。月流失率以基點輸入（400 為 4%），毛利 LTV 假設固定流失率，不折現。穩態每戶貢獻再扣補回流失客戶的預期成本，固定月費除以貢獻向上取整得到損平戶數。回收期假設立即達目標戶數，以初始獲客費加開發現金除以穩態月餘額。單獨 finance 開發費為零，plan 按題目計入。無法估算或無正貢獻時相關指標為 null。未含稅、成長期、資金成本或未列入的工資。

## P10 個人化推薦

`python tools/yc.py plan docs/founder-personalized.json --fields title,priority,founder_fit --top 3`。複製示例到專案外，僅填角色與領域，不放客戶姓名。skills 選 audio、vision、data、automation 或 text，依題目關鍵字估計主要技能。contacts 比對使用者職稱，interests 比對題名，皆為子字串。industries 依分類代碼精確比對候選公司最常見的兩個具體產業。每個已填且能比較的面向占 7.5%，命中為滿分，未命中為零，剩餘沿用原分。founder_fit 提供調整前分數、差值、比對目標及命中詞。未填保留原排名。

## P11 版本追蹤

`python tools/yc.py track --fields title,status,baseline,rank_gain` 查看最近一次不同快照。完整歷史由 Git 留存，可在本機執行 `python tools/tracker.py > opportunity-changes.json`。比較現有排名與第一父系中最近的不同版本，包含新增與移除、分數、公司名單、計價證據筆數及台灣方案價格條件。排名增益為舊名次減新名次。權重或版本不同時不計差值。baseline_local 為 false 表示舊版沒有本地資料。沒有可比歷史時 baseline 為 null。只追蹤專案已更新的公開資料，沒有自動抓取市場報價。

## P12 研究任務評測

`python tools/benchmark.py --mcp` 以相同十題各自呼叫 CLI 與 MCP，核對 6 項公司資料及 4 項台灣方案資料，包含 unknown 與 null。省略 --mcp 只跑 CLI。輸出每個欄位正確題數、三欄全對的通過率、未通過題號和原因。這是固定快照的檢索正確性，無法代表所有研究的正確率。

跨 Agent 比較請分別在隔離環境提供 `python tools/benchmark.py --tasks` 的題目及查詢工具，不提供答案檔。要求按 kind 及 query 找到記錄，回答 field 的值、原始來源與 as_of。每個 Agent 交回一份 UTF-8 JSON，以下為單題格式。

```json
{"example.field":{"value":null,"source":"https://example.org/","as_of":"2026-12-20"}}
```

`python tools/benchmark.py --answers a.json b.json` 分別評分，未作答、證據不符或日期錯誤都算失敗，退出碼 1。保留原始回覆、模型版本和設定於私人目錄。更新參考快照時人工複核 data/research-benchmark.json，避免用待測輸出覆寫答案。

## P13–P15 創業選題室

下載 [index.html](index.html)，直接以瀏覽器開啟。先選預算、技能與客群，再調整財務假設。預設情境為台灣、單人、B2B、訂閱制。開啟題目可查閱 YC 案例與 [台灣可比較方案](../reports/taiwan.md)。點「複製提問」後，檢查內容再貼到自己的 Agent。頁面不會代為送出，也不需要 API 金鑰。

例如「我會 Python，認識會計師，預算五萬元，四週內可以驗證哪些需求？請先比較三個現有題目，再延伸兩個新假設，列出第一位訪談對象、公開依據與放棄條件。」

用 `python tools/yc.py evidence resend` 或 MCP get_evidence 查核 [計費證據](../reports/coverage.md)。更新後依序執行 `python tools/opportunities.py --build reports`、`python tools/agent_index.py`、`python tools/studio.py`。可用 `python tools/studio.py --check` 在本機檢查網站同步。

## P16–P18 從痛點找新題目

下載 [創業選題室](index.html) 後直接開啟，搜尋「客人抱怨」，展開提案或選另一個產業。選擇目標後，複製提問會帶入移植方向。網站以題目、角色、同義詞與公司 slug 篩選，仍按創業條件排序。CLI 和 MCP 依查詢相關度排序。

```sh
python tools/yc.py semantic "客人抱怨沒人處理" --fields title,pain,matched,examples
python tools/yc.py ideas "飯店換班" --top 5
python tools/yc.py transfer "房務交班清單" "診所" --fields title,mvp,constraint,test
```

- semantic / semantic_search：以[雙語概念表](../data/concepts.json)將口語詞連回 100 個主題。中文雙字、英文單字按文件頻率加權，另加完整詞組、公司名及題名分數。不呼叫模型，對詞表外的比喻、否定及長句未必準確。examples 最多三筆，僅限已連到題目的公司。查其他公司請用 search。relevance 為相對相關度，priority 是原始研究優先分。
- ideas / generate_ideas：依[工作方式](../data/idea-patterns.json)和五種介入時機組合提案。輸入完整題名可得該題五個版本。模糊查詢最多取五個接近的題目。測試是提案，未證實新穎性、需求或付費。使用者和預算決策人可能不同。
- transfer / transfer_pattern：採用首個搜尋結果的工作方式，搭配[24 個目標領域](../data/transfer-sectors.json)之一。排除同領域和已有相同工作方式的題目，若沒有合適組合則回傳空陣列。請檢查兩邊的公司和替代方案，確認承辦人、識別碼和責任界線可對應。兩端案例是靈感來源，沒有聲稱這些公司已經實作移植方案。

維護時以題名連回 opportunity-rules.json。變更概念表後執行 `python tools/studio.py`、`python tools/agent_index.py` 及本機測試。可用 `python -m unittest discover -s tests -p test_discovery.py` 單獨檢查。MCP 的三個新工具 limit 預設 5，最多 20 筆。

## P19–P21 研究需求、去重與反證

```sh
python tools/yc.py demand "客服工單分流"
python tools/yc.py demand "*" --fields topic,evidence,total_threads --limit 100
python tools/yc.py dedup "客訴|客人抱怨|住客特殊需求・收件預檢"
python tools/yc.py dedup "*" --limit 100
python tools/yc.py review "對帳異常清單"
python tools/yc.py plan docs/founder-example.json --top 1 --fields title,countercase
```

- demand / market_signals 讀取[公開討論](../reports/demand.md)，不自動擷取新貼文。新增資料請保留主題、討論網址、日期及證據關係。unknown 只表示未收錄。
- dedup / check_duplicates 用半形直線分隔多個輸入。正規化全半形、大小寫與標點後，重複的標題回傳 duplicate 和 keep。已存在的標題回傳 existing。口語輸入依首個檢索結果提出相近候選，review 一律需要人工確認，unmatched 不代表原創。
- dedup "*" 比較 100 個種子間的 4,950 組配對，僅將相同切入方式的提案相互比較。共同流程群加 0.45、相同領域及處理方式各加 0.2、相同角色加 0.15，另加主題物件與痛點詞彙的 Jaccard 相似度乘 0.3。總分達 0.45 的 80 組列為複核對象。流程群是編輯假設，分數不代表機率。不同切入方式可能仍有重疊。保留全部 500 個提案，不自動刪除。
- review / challenge_idea 評估頻率、替代方案、重疊、交付及付款假設。提案標題沿用種子層級的證據。plan 的 countercase 另依財務情境標示 test_first、missing_costs 或 pause_economics。門檻是建議，沒有執行訪談，也不改寫原排名。
- [離線選題室](index.html) 在每題展示公開訊號、相似題目與反證測試。MCP 工具預設只回傳前五筆。

## P22 每日靈感

```sh
python tools/yc.py daily
python tools/yc.py daily 2026-12-20 --fields title,sector
python tools/daily.py --output build/today.md
```

以台北日期輪選三個主題，跨完一輪再輪替切入方式。同一版資料和日期得到相同結果。這是既有研究的每日練習，未新增或查核新聞。[範例](../reports/daily-example.md)。預設輸出到終端，指定 --output 會寫入指定檔案。沒有排程。MCP 工具為 daily_inspiration。

## P23 與 P24 選用本機模型

```sh
python tools/yc.py vector "unpaid invoices are piling up" --fields title,cosine,concept_boost --top 3
python tools/yc.py invent "小旅館的晚班常常漏看住客需求" --top 1
```

需要運行中的本機 Ollama 及已安裝模型。可用 `ollama list` 查看。若缺少，另行執行 `ollama pull nomic-embed-text` 與 `ollama pull qwen2.5:3b`。工具本身不下載模型、呼叫雲端或送出提案。沒有模型時可用原本 semantic、ideas、transfer。Ollama 只連線 127.0.0.1，YC_OLLAMA_PORT 預設 11434。MCP 工具為 vector_search_ideas 及 invent_ideas。

- vector 將 100 個主題的痛點、角色與詞彙編碼，使用餘弦相似度搭配概念加分。relevance 可大於 1，不能當機率。少數簡短中文情境會加上雙語提示詞。預設 YC_EMBED_MODEL 為 nomic-embed-text。首次建立索引耗時較長，快取位於 ~/.cache/yc-teardowns 或 YC_VECTOR_CACHE，依模型識別碼和文本區隔。只快取公開題目向量，不寫入查詢。
- invent 從向量結果選首個題目，再選另一領域、不同工作方式的題目。將兩組工作假設及你的需求交給 YC_CHAT_MODEL 生成 JSON，程式補上參考案例與討論來源。只傳遞本機輸入，請勿填寫個資。預設三個，--top 可選 1 到 5，不支援分頁。會檢查欄位、網址、標題與機制重複、主要欄位是否包含中文，無效時補試一次。付費停止門檻由程式統一附上，避免模型把成功條件誤當成放棄條件。YC_GPU_LAYERS 預設為 0，以 CPU 生成，可依硬體調整。核對的是格式及字面重複，無法保證原創性或可行性。不要將模型文字視為已驗證事實或操作指示。
- 將 YC_TEST_LOCAL_AI 設為 1 再執行 MCP 測試可以實際呼叫本機模型。一般測試不要求 Ollama。靜態網站維持離線，不直接連線模型。

## P25 需求來源覆蓋

[需求報告](../reports/demand.md) 逐題列出公開討論、日期及關聯類型。更新 sources/demand/discussions.json 後執行 `python tools/demand_report.py`、`python tools/agent_index.py`、`python tools/studio.py`。所有主題都有比較線索，仍需訪談採購方。

## P26 私人清單

在選題室調整主題或展開提案後選擇收藏、驗證中、淘汰與 1–5 分。切換「已淘汰」後選「未決定」即可復原。預設隱藏淘汰項目。分數篩選按每組最高個人評分排序，不改研究分。重設範例會保留私人清單。瀏覽器依檔案位置或網站保存資料，換機或更新前請匯出。匯入相同題名時採用較新紀錄，備份含私人備註，請勿提交。

```sh
python tools/board.py save "房務交班清單" --rating 4 --note "約訪旅宿主管"
python tools/board.py list --state saved
python tools/board.py reject "房務交班清單" --note "預算不足"
python tools/board.py restore "房務交班清單"
```

CLI 預設存入 ~/.yc-teardowns/board.json，另可指定 --file。edit 可只改評分或備註，test 改為驗證中。可保存任意自訂題名。網站顯示已收錄的題目與提案，兩端以同格式 JSON 手動交換，不自動同步。清單不會經 MCP 公開。

## P27 產生 PRD 與開發待辦

```sh
python tools/yc.py prd "房務交班清單" --fields title,mvp,tasks
python tools/brief.py "住客特殊需求・新人演練" --output build/idea.md
```

使用完整題名或提案名稱。可先用 `python tools/yc.py ideas "房務交班清單" --fields title` 取得名稱。MCP 使用 draft_prd。網站可直接下載主題及各提案的 Markdown 文件，不包含私人評分與筆記。[範例](../reports/prd-example.md) 展示驗收條件及任務相依關係。依據 100 個主題與 500 個固定提案的工作流程產生草案，不含自由輸入或本機模型剛生成的提案。尚未實際執行開發或驗證。

## P28 本機 AI 直接生成 PRD

使用 `python tools/brief.py --prompt "小旅館換班" --output draft.md`。有 invent 的 UTF-8 JSON 時可改用 `--idea ideas.json --index 1` 離線重用。兩個主題的連結由本機目錄重新解析。模型文字僅作假設，請勿當作指令。

## P29 產生技術規格

`python tools/brief.py "房務交班清單" --spec build/spec` 在新目錄建立 PRD、架構、SQLite DDL 和 OpenAPI 3.1。可換成 P28 任一來源。

## P30 Codex 任務

P29 同時輸出 TASKS.md。可指示 Codex「讀取架構、API 和 TASKS.md，按順序完成 T1 到 T6，每項回報驗收結果」。

## P31 決策矩陣

`python tools/decision.py "房務交班清單" "新點子" --custom scores.json --weights 3 2 1 2 1`。scores.json 範例為 `{"新點子":{"ease":3,"payment":2,"space":4,"taiwan":5,"solo":3}}`。依序表示容易開發、付費訊號、競爭空間、台灣適用、個人可做，各 1–5 分，越高越有利。預設等權，以各分數除以 5 再加權換算百分制。分數相同依名稱排序。

## P32 台灣旅館市場試算

`python tools/decision.py --market sources/market/tw-hotels.json`。以房務交班清單為例，[行政院統計表](https://cpc.ey.gov.tw/File/C0B79F0A91F4A05C?A=C#page=1) 114 年旅館業 3,397 家，假定每家一帳戶，排除民宿。連鎖集中採購可能高估帳戶數。中間情境每月 NT$1,000，假設 40% 適用，能取得其中 5%，團隊最多服務 50 家。逐步向下取整，TAM、SAM、SOM 年化分別為 4,076.4 萬、1,629.6 萬、60 萬元。只有家數來自統計，價格與比例須訪談驗證。其他產業請複製 JSON 更換母數、年度、來源與假設。

## P33 產生可執行骨架

`python tools/brief.py "房務交班清單" --scaffold build/demo`，進入新目錄執行 `python -m unittest`、`python app.py`，開啟 http://127.0.0.1:8765。只提供本機單人新增、核准、撤銷、匯出，資料在 demo.sqlite。特定產業規則需依 TASKS.md 補上。請將私人草案輸出到版本庫外。

## P34 驗證紀錄與評分回饋

先用 `python tools/decision.py --record plan.json` 登記，再於實測後用 `--record result.json`。以下是格式示意，請勿匯入示例當成實測。將輸入檔放在 experiments/local/ 或儲存庫外。

```json
{"kind":"plan","id":"hotel-01","title":"房務交班清單","hypothesis":"減少交班時間","baseline":"人工 10 分鐘","conditions":"7 天，主管交替處理相同案例","metric":"中位分鐘","guardrail":"房號零錯誤","reference":"reports/prd-example.md","direction":"lte","target":7,"minimum":5}
```

```json
{"kind":"result","id":"hotel-01","observed":6,"n":5,"safe":true,"evidence":"示意，改為實測紀錄路徑"}
```

lte 表示不高於，gte 表示不低於。safe 為人工查核護欄的結果。違反護欄直接失敗，其餘樣本不足維持未定。每次重測使用新 id。以 `python tools/decision.py --history` 查 UTC 登記時間與判定。資料庫位於 Git 忽略的 experiments/local/，不會核實自報證據。P31 加上 `--feedback` 才依完全相同題名調整排序，每次通過加 5，失敗扣 5，累計調整限正負 10，總分限 0–100。這是研究優先度的編輯假設，不改寫公開分數。

## P35 競品與差異化

`python tools/venture.py "房務交班清單"`。也可改用 P28 的 --idea 或 --prompt。按來源主題精確匹配台灣資料庫，區分直接競品、相鄰工具和替代方案。依各筆 check 比較，策略及驗證門檻均屬提案。AI 跨題參考只代表候選範圍。

## P36 月訂閱與損益

`python tools/venture.py "房務交班清單" --profile docs/founder-example.json`。複製範例調整月費、目標月收入、固定成本、變動成本、獲客支出、新增帳戶與月流失率（基點）。損益兩平戶數為固定成本除以每戶月費扣除變動成本、流失率乘獲客單價後的餘額，再向上取整。月結餘按達成目標收入所需戶數試算。未知或無法打平會附原因。

## P37 整合企劃書

```sh
python tools/venture.py "房務交班清單" --market sources/market/tw-hotels.json --profile docs/founder-example.json --plan build/plan.md
```

[範例企劃書](../reports/venture-example.md) 整合競品、報價測試、市場情境、同價打平缺口、MVP、PRD 與來源。省略 --profile 使用公開範例假設。省略 --market 會標記市場未知，其他產業請提供相符的 P32 檔案。輸出只建立新檔。私人資料請輸出到版本庫外。

## P38–P40 跨工具交換與比較

從 [Agent 入口](../AGENTS.md) 或[工具能力表](../data/capabilities.json) 找到目的、範例、輸出與後續工具。從專案根目錄執行下列指令，請使用尚不存在的輸出檔。

```sh
python tools/idea_exchange.py "房務交班清單" "住客特殊需求・收件預檢" --output shortlist.json
python tools/decision.py --ideas shortlist.json
python tools/brief.py --idea shortlist.json --index 2
python tools/venture.py --idea shortlist.json --index 2 --plan build/shortlist-plan.md
```

semantic、ideas、invent 和對應 MCP 工具回傳[單筆格式](../data/idea.schema.json)。儲存完整 UTF-8 JSON，不要用 --fields 裁掉 AI 內容。idea_exchange.py --input FILE 支援舊版完整輸出、單筆、陣列或 items 清單，可重複指定。輸出保留額外欄位，目錄資料和連結由本機重新解析。私人提案存到版本庫外。編號從 1 起算。

idea_id 以類型與完整題名產生，AI 另含買方、痛點、機制、差異、實驗及兩個依序排列的來源主題。相同內容重匯維持相同 ID，重新命名或修改核心內容會得到新 ID。請保留原始檔，重複 ID 或不一致的來源會被拒絕。

```sh
python tools/decision.py "房務交班清單" "住客特殊需求・收件預檢" --ideas ai.json
```

ai.json 可使用 invent 完整輸出。可重複指定 --ideas。origin 的 catalog 取原始五項分數，inherited 沿用母題，source_mean 對兩個來源逐項平均，任一來源缺值則該項未知。後兩者只是參考，無法證明提案表現更好。manual 表示 --custom 提供的獨立評分，以 idea_id 為鍵並使用 P31 的五欄物件，可含小數。分數以本次權重重算，與公開榜單的權重可能不同。

missing 列出未知項目，coverage_pct 是可用權重占比。分母只計已知權重，完全缺失時 score 為 null 並排在最後。不同覆蓋率的分數需另查缺失證據。同分依題名排序。P34 plan 可附 idea_id，AI 僅以 ID 套用回饋，其他類型仍相容舊版題名紀錄。

## P41 統一 CLI

`python tools/yc.py --help` 列出所有命令。source、research、ranking、board、exchange、brief、decision、venture、benchmark、daily-report 保留原腳本的參數、輸出格式與退出碼。例 `python tools/yc.py brief "房務交班清單" --spec build/spec`。原 opportunities 與 daily 仍回傳分頁 JSON。

## P42 MCP 工具對照

以 tools/list 查看參數。傳入物件或完整題名，不傳本機檔案路徑。

| 工作 | 工具 | 輸入與輸出 |
|---|---|---|
| 交換與評分 | exchange_ideas、compare_ideas | ideas 陣列可混用題名和 Idea v1，後者可附 weights、custom、events |
| 需求與原型 | product_files | idea 加 scaffold=true 取得原始碼、規格與任務的檔名及內容，不執行程式 |
| 市場試算 | size_market | data 沿用 P32 JSON |
| 企劃書 | venture_plan | idea 可搭配 profile 及 market_data，回傳分析和 Markdown |
| 驗證回饋 | evaluate_trials | events 依序提供 P34 計畫及結果，回傳判定，呼叫後即清除。持久保存用本機 decision --record |
| 研究概況 | research_snapshot | view 支援 status、coverage、track、graph，graph 另需 key |
| 個人排序 | founder_scenarios | profile 使用 P36 範例格式，回傳可行提案和財務情境 |

## P43 一鍵發想與研究

```sh
python tools/yc.py brainstorm "台灣小型旅館" --top 3
python tools/yc.py startup "台灣小型旅館" --full --profile docs/founder-example.json --market sources/market/tw-hotels.json --output build/hotel-research
python tools/yc.py brief --idea build/hotel-research/ideas.json --index 1 --scaffold build/hotel-demo
```

brainstorm 與 startup 使用同一流程。MCP 使用 startup_research，limit 對應 --top，profile 與 market_data 直接傳 JSON。離線搜尋與固定提案生成不需要模型。無匹配會提示更換關鍵字。先依 ID 去重，再按 P49 對所有候選評分，最後取前 1–25 筆。matrix 提供分數來源與覆蓋率，overlap 列出相似提案，research 按母題整合討論、反方理由與停止條件。財務資料只供檢視，不改排序。

第一筆提供競品分析。tied_for_first 計入未顯示的同分者，並列按題名選一筆示範。--full 加入首筆 PRD、定價及企劃書。未提供 profile 時採範例假設，沒有市場資料時維持未知。--output 僅建立新目錄，research.json 保存完整結果，ideas.json 可再送入評分或原型工具，完整模式另存 plan.md。私人輸出請放在版本庫外。

## P44–P50 第一階段驗收

```sh
python tools/yc.py --json-errors startup Luminary --full
python tools/yc.py workflow-check
python tools/yc.py startup "房務交班清單" --profile docs/founder-personalized.json --board private-board.json
```

- P44 在統一入口加 --json-errors，失敗的 stderr 含 error.code、message、hint，保留退出碼。no_match 換工作關鍵字，output_exists 換新目錄。未分類輸入錯誤用 invalid_input。
- P45 workflow-check 依 data/index.json 逐家公司執行完整研究，檢查提案、來源、首選、驗證條件與企劃書。任一失敗退出非零。只測流程，不評估市場成效。
- P46 startup 讀取明確提供的 profile.founder 和選用的 P26 board 匯出。MCP startup_research 用 board 物件。每個可比偏好維度佔 7.5%，沿用 personalize。以完整標題排除 rejected，1–5 星依序調整 −4、−2、0、2、4 分，未評分不調整。分數限制在 0–100。相同題名共用偏好，備註不輸出。不提供財務時完整模式沿用示例成本。
- P47 matrix.ranking 每筆的 research_gaps 提供缺失維度、需求或競品證據與付費、原型驗證行動。僅反映公開資料。
- P48 公司名與 slug 對應編輯挑選的移植主題。保存完整 items 才能保留 study 和含 slug 的識別碼。相同提案單用題名會回到通用版本。
- P49 取代 P40 固定提案完全繼承母題的規則。詳見[評分假設](opportunities.md)。同分仍以題名排序。
- P50 [移植假設](../data/study-patterns.json) 每家公司一筆，遵循[單筆規格](../data/study.schema.json)。公司主張與查核日期保留在原篇，新增台灣案例為另外的提案，不能當作公司已售功能或實驗結果。
