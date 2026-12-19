# 架构说明｜Architecture

本文说明专案的分层结构、核心功能与设计原则。路线图见 [roadmap.md](roadmap.md)。

## 架构图

```
┌────────────────────── 人工撰写层（权威分析）──────────────────────┐
│  batches/W27/*.md        拆解文章（公司宣称 / 编辑推论 / 实验提案）  │
│  experiments/            带日期的实验记录（假设、门槛、结果）         │
│  skills/product-teardown/SKILL.md   分析方法（四段式流程）          │
└───────────────┬──────────────────────────────┬─────────────────────┘
                │ 索引                          │ 方法依据
                ▼                              ▼
┌──────── 数据层（机器产生，不覆盖人工内容）────────┐
│  data/index.json           已发布拆解的索引（17 笔）     │
│  data/catalog/*.json       各批次事实索引（F24–W27）     │
│  sources/yc/W27/manifest.json  已确认的官方来源连结       │
└───────────┬──────────────────────────┬──────────────────┘
            ▲ 读取                      ▲ 生成
┌───────────┴──────── 工具层（tools/）────────────────────┐
│  find_source.py      离线查询来源（无网络）                  │
│  collect_yc.py       单一公司页面抓取（需明确授权，或用 fixture）│
│  import_directory.py 从本机 CSV 生成 catalog（不覆盖既有目录）  │
│  reconcile_yc_rosters.py  离线比对 catalog 与名单证据          │
│  check_consistency.py     检查 index / manifest / catalog 一致  │
└──────────────────────────────────────────────────────────┘
        ▲ 测试：tests/（离线，合成 HTML fixture）
        原始资料：raw/（已 gitignore，仅限本机，不公开）
```

## 设计原则

- **三层分离**：人工分析、机器产生的数据、原始抓取分开存放，任何工具都不得覆盖人工内容。
- **证据分级**：区分「已观察」「公司宣称」「编辑推论」「未知」；公司宣称不等于实验结果。
- **授权优先**：默认离线查询；线上抓取仅限单一页面且需明确授权，遵守 [YC 条款](https://www.ycombinator.com/legal/)。
- **离线可验证**：测试不依赖网络。

## 核心功能

1. **离线来源查询**（`tools/find_source.py`）：按名称、slug 或标签查找官方 YC 连结，不发网络请求。
   ```sh
   python tools/find_source.py plyxl --batch W27
   ```
2. **单一公司资料抓取**（`tools/collect_yc.py`）：一次一个指定页面；验证 HTTPS，仅允许同主机的公司页面重定向；只提取标题与描述 metadata 并记录 HTML hash，不保存完整 HTML；输出只能建立新文件。详见 [yc-collection.md](yc-collection.md)。
3. **历史事实索引**（`tools/import_directory.py`）：从本机 CSV 按批次生成 `data/catalog/`，检查预期数量与快照日期，输出目录已存在时拒绝执行。
4. **标准化拆解流程**（`skills/product-teardown/SKILL.md`）：来源 → 功能与价值 → 趋势 → 验证四段式。
5. **实验框架**（`experiments/`）：预先声明假设、基准、门槛与护栏；状态为 `proposed` / `passed` / `failed` / `inconclusive`。
6. **离线测试**（`tests/`）：
   ```sh
   python -m unittest discover -s tests -v
   ```
