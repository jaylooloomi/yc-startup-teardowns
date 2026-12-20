import importlib.util
from pathlib import Path
import sys
import unittest


@unittest.skipUnless(importlib.util.find_spec("mcp"), "optional MCP SDK")
class Server(unittest.IsolatedAsyncioTestCase):
    async def test_stdio(self):
        from mcp import ClientSession, StdioServerParameters
        from mcp.client.stdio import stdio_client
        import os
        script = Path(__file__).resolve().parents[1] / "tools/yc_mcp.py"
        params = StdioServerParameters(command=sys.executable, args=[str(script)],
                                       env={k: os.environ[k] for k in ("PYTHONPATH", "YC_CHAT_MODEL", "YC_EMBED_MODEL",
                                           "YC_VECTOR_CACHE", "YC_OLLAMA_PORT", "YC_GPU_LAYERS") if k in os.environ})
        cases = dict(draft_prd=dict(title="房務交班清單"), daily_inspiration={}, challenge_idea=dict(query="客服工單分流"),
                     check_duplicates=dict(query="客訴"),
                     market_signals=dict(query="客服工單分流"),
                     transfer_pattern=dict(source="房務交班清單", target="診所"),
                     generate_ideas=dict(query="客服"),
                     semantic_search=dict(query="帳對不起來"),
                     taiwan_competitors=dict(query="房務"), search_companies=dict(query="plyxl"), get_company=dict(slug="plyxl"),
                     compare_companies=dict(first="plyxl", second="operon"),
                     find_similar_companies=dict(slug="atlia"), discover_pain_points={},
                     get_market_trends=dict(year=2026), rank_opportunities={},
                     generate_mvp_plan=dict(title="房務交班清單"), get_evidence=dict(slug="atlia"))
        title = "房務交班清單"
        pair = [title, "住客特殊需求・收件預檢"]
        import json
        profile = json.loads((script.parents[1] / "docs/founder-example.json").read_bytes())
        cases.update(startup_research=dict(query="台灣小型旅館", limit=2, full=True),
                     research_snapshot=dict(view="graph", key="atlia"),
                     founder_scenarios=dict(profile=profile, limit=1), exchange_ideas=dict(ideas=pair), compare_ideas=dict(ideas=pair),
                     product_files=dict(idea=title, scaffold=True), venture_plan=dict(idea=title),
                     evaluate_trials=dict(events=[dict(kind="plan", id="test", title=title, hypothesis="h",
                         baseline="b", conditions="7d", metric="min", guardrail="safe", reference="demo",
                         direction="lte", minimum=5, target=4),
                         dict(kind="result", id="test", observed=3, n=5, safe=True, evidence="fixture")]),
                     size_market=dict(data=dict(scope="test", period=2025, units=100, source="https://example.com",
                         assumptions=[dict(monthly_twd=20, eligible_pct=50, capture_pct=10, capacity=4)])))
        async with stdio_client(params) as streams, ClientSession(*streams) as client:
            await client.initialize()
            optional = dict(invent_ideas=dict(query="小旅館房務交接", limit=1), vector_search_ideas=dict(query="飯店交班", limit=1))
            self.assertEqual(set(cases) | set(optional), {t.name for t in (await client.list_tools()).tools})
            if os.getenv("YC_TEST_LOCAL_AI") == "1":
                cases.update(optional)
            for name, args in cases.items():
                result = await client.call_tool(name, args)
                self.assertFalse(result.isError, result.content)
                self.assertTrue(result.content, name)
                if name in ("startup_research", "product_files", "evaluate_trials", "size_market"):
                    payload = result.structuredContent or json.loads(result.content[0].text)
                if name == "startup_research":
                    import subprocess
                    cli = subprocess.check_output([sys.executable, str(script.with_name("yc.py")),
                        "startup", "台灣小型旅館", "--top", "2", "--full"])
                    self.assertEqual(payload, json.loads(cli))
                if name == "product_files":
                    self.assertIn("app.py", payload)
                if name == "evaluate_trials":
                    self.assertEqual(payload["items"][0]["status"], "passed")
                if name == "size_market":
                    self.assertEqual(payload["scenarios"][0]["accounts"]["SOM"], 4)
                if name == "invent_ideas":
                    idea = json.loads(result.content[0].text)
                    self.assertEqual(idea["status"], "proposed")
                    self.assertEqual(len(idea["references"]), 2)
                    self.assertEqual(idea["stop_source"], "editorial")
