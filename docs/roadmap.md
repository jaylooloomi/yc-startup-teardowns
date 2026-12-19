# 路线图｜Roadmap

依据目前专案状态整理的开发方向，尚未排定时程。架构见 [architecture.md](architecture.md)。

## 现况（2026-12）

- 已发布拆解：17 篇（均为 W27）。
- W27 来源 manifest：9 个逐一确认的连结，与拆解是两个独立集合，非完整批次。
- 实验：17 个均为 `proposed`；Plyxl 实验材料已备妥，待真人执行。
- 测试：已覆盖所有工具；`tools/check_consistency.py` 检查 index、manifest 与 catalog 一致（方向 2、5 第一步已完成）。
- 趋势：第一份报告 [W27 Agent 基础设施](../reports/W27-agent-infra.md)（34/34 已分类，第二版依边界规则重审：基础设施 5、应用 7、其他 21、未知 1）；跨批次比较见 [F26 vs W27](../reports/F26-vs-W27-agent-infra.md)（F26 抽样 68/239，基础设施 19%，与 W27 的 15% 无可分辨差异；训练数据／RL 环境类公司 F26 明显较多）。[三批比较](../reports/S26-F26-W27-agent-infra.md) 加入 S26 抽样 68/226，基础设施 7 家，训练数据／RL 环境 7 家，与 F26 的 8 家仅差一家。下一步是第二人复核分类。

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
