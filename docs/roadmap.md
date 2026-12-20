# 路线图｜Roadmap

[自動評分引擎](../docs/opportunities.md) · [最新驗證排名](../reports/opportunity-ranking.md) · [互動調權](../reports/opportunity-ranking.html)

依据目前专案状态整理的开发方向，尚未排定时程。架构见 [architecture.md](architecture.md)。

## 现况（2026-12）

- 已发布拆解：17 篇（均为 W27）。
- W27 来源 manifest：9 个逐一确认的连结，与拆解是两个独立集合，非完整批次。
- 实验：17 个均为 `proposed`；Plyxl 实验材料已备妥，待真人执行。
- 测试：已覆盖所有工具；`tools/check_consistency.py` 检查 index、manifest 与 catalog 一致（方向 2、5 第一步已完成）。
- 趋势：第一份报告 [W27 Agent 基础设施](../reports/W27-agent-infra.md)（34/34 已分类，第二版依边界规则重审：基础设施 5、应用 7、其他 21、未知 1）；跨批次比较见 [F26 vs W27](../reports/F26-vs-W27-agent-infra.md)（F26 抽样 68/239，基础设施 19%，与 W27 的 15% 无可分辨差异；训练数据／RL 环境类公司 F26 明显较多）。[三批比较](../reports/S26-F26-W27-agent-infra.md) 加入 S26 抽样 68/226，基础设施 7 家，训练数据／RL 环境 7 家，与 F26 的 8 家仅差一家。下一步是第二人复核分类。

## 公司分类与下一阶段

截至 2026-12-20，[分类规范 v1](company-classification.md) 已有 680 条记录。参阅[工具与运行说明](research.md)。

|阶段|已交付|限制与下一步|
|---|---|---|
|P1|查询、统计、Markdown 报告、离线看板、盲审导入导出与一致性检查|需独立评审者实际复核 220 个边界案例及其余样本|
|P2|[五年抽样](../reports/2022-2026-sample.md) 646 条及 W27 34 条，[行业与客户](../reports/industry-customer.md) 已评估 680 条|[收费与客群复核](../reports/commercial.md) 后，行业 3 条、客户 79 条、收费 501 条证据不足|
|P3|[四项机会、排序与验证方案](../reports/opportunities.md)|尚无用户访谈或实测结果|
|P4|每日雷达、周报、月报|在本地按需运行，依赖归档输入，未自动抓取 YC|

## 方向

| # | 方向 | 说明 | 完成标准 |
|---|---|---|---|
| 1 | 扩大 W27 覆盖 | 增加经人工确认的来源与拆解 | manifest 与 `data/index.json` 同步增加，`coverage` 字段如实更新 |
| 2 | 串接数据层 | `data/index.json`、`data/catalog/` 与 manifest 目前没有互相连结 | 新增一致性检查脚本，并纳入测试 |
| 3 | 执行实验 | 将现有提案付诸实验 | 至少一个实验有带日期的结果（`passed` / `failed` / `inconclusive`） |
| 4 | 趋势分析 | 依 SKILL.md 的趋势规则，用 catalog 做批次趋势 | 报告注明分母、抽样规则与截止日期 |
| 5 | 补强测试 | 为 `find_source.py`、`import_directory.py` 加测试 | 离线测试覆盖三个工具 |
| 6 | 方法泛化 | 将 SKILL.md 应用到 YC 以外的产品／竞品 | 至少一篇非 YC 来源的拆解示例 |

## 不做的事

- 不批量爬取或镜像 YC 页面。
- 不把公司宣称当作实验结果发布。
- 不公开 `raw/` 中的原始资料。

## P9–P12

[財務情境、個人化推薦、Git 版本追蹤與研究評測](agent-workflows.md) 可在本機按需執行。尚無外部模型獨立測試或實際營收資料。

## P16–P18

[概念搜尋、點子生成、跨產業移植](agent-workflows.md) 已整合至本機 CLI、MCP 與離線選題室。

## P19–P21

[公開需求研究、相似提案複核、失敗假設測試](agent-workflows.md) 已整合。P25 已補充其餘 89 題的討論索引，含間接證據。

## P22–P24

[按需每日靈感、本機向量查詢與生成提案](agent-workflows.md)。維持無排程，模型為選用依賴。

## P25–P27

[討論證據、個人清單及 PRD](agent-workflows.md) 已整合。所有 100 題有公開討論，含間接案例。個人資料只留本機。

## P28–P37

[操作指南](agent-workflows.md) 涵蓋本機 AI 轉 PRD、規格與任務、決策矩陣、市場試算、原型及驗證回饋。P35–P37 新增競品分析、訂閱定價和[整合企劃書](../reports/venture-example.md)。

## P38–P40

[Agent 入口與工具索引](../AGENTS.md)、[點子交換格式](../data/idea.schema.json) 與[混合評分流程](agent-workflows.md) 已整合。

## P41–P43

[統一 CLI、MCP 與一鍵離線研究](agent-workflows.md) 已整合。私人紀錄由本機管理。

## P44–P50

第一階段已完成。17 篇 W27 拆解均可產生提案與驗證計畫。詳見[驗收與限制](agent-workflows.md)。真人測試結果仍未知。
