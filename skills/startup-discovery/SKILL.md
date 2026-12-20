---
name: startup-discovery
description: Select startup ideas for a founder with concrete constraints using the YC Startup Teardowns repository.
---

# Select startup ideas for a founder with concrete constraints

From the repository root run `python tools/yc.py opportunities --top 5`. Substitute requested slugs or topic when applicable. Use `python tools/yc.py status` for scope.

Record budget, weeks and buyer. Compare the leading three tasks with one lower-ranked alternative. Return fit, strongest counterexample and one missing interview per finalist.

Cite dated records by slug and source URL. Mark observations, claims, inferences and unknowns separately. Do not scrape pages or treat keyword matches as verified demand. Proposed tests stay proposed until run.

Find a concrete pain via `python tools/yc.py semantic QUERY`, inspect the matches, then use `python tools/yc.py ideas TITLE` or `python tools/yc.py transfer TITLE SECTOR`. Treat each output as a hypothesis. Check that the two contexts share a decision and the required input exists. Reject impractical transfers.
