---
name: opportunity-scoring
description: Rank opportunities and explain sensitivity to scoring assumptions using the YC Startup Teardowns repository.
---

# Rank opportunities and explain sensitivity to scoring assumptions

From the repository root run `python tools/yc.py opportunities --top 5`. Substitute requested slugs or topic when applicable. Use `python tools/yc.py status` for scope.

Read docs/opportunities.md. Report weights, priced/n, missing dimensions and priority. Re-run with --solo or --market taiwan and identify rank changes. Explain why weak coverage limits conclusions.

Cite dated records by slug and source URL. Mark observations, claims, inferences and unknowns separately. Do not scrape pages or treat keyword matches as verified demand. Proposed tests stay proposed until run.
