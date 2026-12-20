import json
import sqlite3
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import brief


class Delivery(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.out = Path(folder.name) / "demo"
        self.b = brief.brief("房務交班清單")

    def test_saved(self):
        row = dict.fromkeys("title buyer problem mechanism difference experiment".split(), "換班草案")
        row["references"] = [{"topic": t, "url": "fake"} for t in list(brief.workflows())[:2]]
        doc = brief.markdown(brief.from_idea(row))
        self.assertIn("換班草案", doc)
        self.assertNotIn("fake", doc)
        row["title"] = "<script>"
        self.assertRaises(ValueError, brief.from_idea, row)

    def test_spec(self):
        from delivery import bundle
        bundle(self.b, self.out, "draft")
        db = sqlite3.connect(":memory:")
        db.executescript((self.out / "schema.sql").read_text())
        self.assertEqual([], db.execute("SELECT * FROM approved").fetchall())
        api = json.loads((self.out / "openapi.json").read_bytes())
        self.assertIn("patch", api["paths"]["/cases"])
        self.assertRaises(FileExistsError, bundle, self.b, self.out, "again")

    def test_cards(self):
        from delivery import bundle
        bundle(self.b, self.out, "draft")
        cards = (self.out / "TASKS.md").read_text("utf8")
        self.assertEqual(cards.count("## [ ]"), 6)
        self.assertIn("前置項目 T5", cards)

    def test_matrix(self):
        from decision import matrix, KEYS
        titles = [self.b["title"], "demo"]
        custom = {"demo": dict.fromkeys(KEYS, 1)}
        r = matrix(titles, [1, 0, 0, 0, 0], custom)["ranking"]
        self.assertEqual([100, 20], [x["score"] for x in r])
        self.assertRaises(ValueError, matrix, titles, [0]*5, custom)

    def test_market(self):
        from decision import market, ROOT, read
        data = read(ROOT / "sources/market/tw-hotels.json")
        mid = market(data)["scenarios"][1]
        self.assertEqual(mid["accounts"], dict(TAM=3397, SAM=1358, SOM=50))
        self.assertEqual(mid["annual_twd"]["SOM"], 600000)
        data["assumptions"][0]["capture_pct"] = 101
        self.assertRaises(ValueError, market, data)

    def test_scaffold(self):
        import subprocess
        from delivery import scaffold
        self.b["title"] = "<script>"
        scaffold(self.b, self.out, "draft")
        self.assertIn("&lt;script&gt;", (self.out / "index.html").read_text("utf8"))
        subprocess.run([sys.executable, "-m", "unittest"], cwd=self.out, check=True, timeout=20)

    def test_feedback(self):
        from trials import history, adjust, outcome
        plan = dict(kind="plan", id="demo", title="x", hypothesis="h", baseline="b", conditions="7d",
                    metric="minutes", guardrail="accuracy", reference="prd", direction="lte", target=4, minimum=5)
        r = dict(kind="result", id="demo", observed=4, safe=True, n=5, evidence="synthetic")
        self.assertRaises(ValueError, history, r, self.out)
        self.assertEqual(history(plan, self.out)[0]["status"], "proposed")
        self.assertRaises(ValueError, history, plan, self.out)
        self.assertEqual(outcome(plan, dict(r, n=2)), "inconclusive")
        self.assertEqual(outcome(plan, dict(r, safe=False)), "failed")
        trials = history(r, self.out)
        self.assertRaises(ValueError, history, r, self.out)
        result = adjust(dict(ranking=[dict(title="x", score=50)]), trials)
        self.assertEqual(result["ranking"][0]["score"], 55)

    def test_competition(self):
        from venture import competition
        result = competition(self.b)
        self.assertEqual(result["direct_match"], "unknown")
        self.assertIn("TRAIWAN", [x["name"] for x in result["candidates"]])
        self.assertEqual(competition(dict(self.b, seed="missing"))["candidates"], [])
        self.assertTrue(competition(dict(self.b, seeds=["missing", self.b["seed"]]))["candidates"])

    def test_business(self):
        from venture import business, read, ROOT
        p = read(ROOT / "docs/founder-example.json")
        rows = business(self.b, p)["scenarios"]
        self.assertEqual([r["price_twd"] for r in rows], [1592, 1990, 2388])
        self.assertEqual(rows[1]["steady_break_even_accounts"], 17)
        p["finance"]["new_accounts"] = 0
        self.assertIsNone(business(self.b, p)["scenarios"][0]["steady_break_even_accounts"])
        p["finance"]["variable_per_account_twd"] = 5000
        p["finance"]["new_accounts"] = 5
        self.assertTrue(business(self.b, p)["scenarios"][0]["break_even_note"])
        self.assertRaises(ValueError, business, self.b, dict(p, preferred_model="sales"))

    def test_plan(self):
        from venture import ROOT, competition, business, plan, read
        profile = read(ROOT / "docs/founder-example.json")
        result = dict(competition=competition(self.b), business=business(self.b, profile))
        self.assertIn("市場母數未知", plan(self.b, result, profile, None))
        doc = plan(self.b, result, profile, read(ROOT / "sources/market/tw-hotels.json"))
        self.assertIn("尚缺 2 戶", doc)
        self.assertIn("單戶貢獻非正", doc)
        self.assertIn("T6", doc)
        self.assertEqual(doc, (ROOT / "reports/venture-example.md").read_text("utf8"))

    def test_all_ideas(self):
        from idea_exchange import titles, normalize
        from decision import matrix
        all_titles = list(titles())
        rows = matrix(all_titles, [1]*5, {})["ranking"]
        self.assertEqual(len({r["idea_id"] for r in rows}), 600)
        self.assertEqual(sum(r["origin"] == "proposal_estimate" for r in rows), 500)
        self.assertTrue(all(r["score"] is not None for r in rows))
        unknown = next(r for r in rows if "payment" in r["missing"])
        self.assertEqual(unknown["coverage_pct"], 80)
        pair = matrix([unknown["title"], self.b["title"]], [0, 1, 0, 0, 0], {})["ranking"]
        self.assertIsNone(pair[-1]["score"])
        self.assertRaises(ValueError, normalize, dict(normalize(all_titles[0]), idea_id="forged"))

    def test_mixed_exchange(self):
        from argparse import Namespace
        from decision import KEYS, matrix
        from idea_exchange import normalize, load_items
        from local_ai import FIELDS
        from trials import adjust
        topic = self.b["title"]
        proposal = "住客特殊需求・收件預檢"
        seeds = [topic, next(t for t in brief.workflows() if t != topic)]
        ai = dict.fromkeys(FIELDS, "跨業提案")
        ai["references"] = [dict(topic=t) for t in seeds]
        self.out.write_text(json.dumps(dict(items=[normalize(topic), normalize(proposal), ai])), "utf8")
        original = brief.markdown(self.b)
        items = load_items(self.out)
        self.assertEqual(brief.markdown(brief.brief(topic)), original)
        for index, item in enumerate(items, 1):
            args = Namespace(idea=self.out, prompt=None, index=index)
            self.assertEqual(brief.resolve(args)["title"], item["title"])
        uid = items[-1]["idea_id"]
        self.assertEqual(normalize(items[-1])["idea_id"], uid)
        self.assertNotEqual(normalize(dict(ai, buyer="另一位"))["idea_id"], uid)
        result = matrix([], [1]*5, {}, items)
        scores = {r["origin"]: r["score"] for r in result["ranking"]}
        self.assertTrue(all(r["design"] for r in result["ranking"] if r["idea_kind"] == "proposal"))
        self.assertIn("source_mean", scores)
        custom = {uid: dict.fromkeys(KEYS, 2)}
        result = matrix([], [1]*5, custom, items)
        adjust(result, [dict(plan=dict(id="x", title=ai["title"], idea_id=uid), status="passed")])
        self.assertEqual(next(r["score"] for r in result["ranking"] if r["idea_id"] == uid), 45)
        self.assertRaises(ValueError, matrix, [topic], [1]*5, {}, items)

    def test_routes(self):
        from research import ROOT, read
        routes = read(ROOT / "data/capabilities.json")
        for name, entry in routes.items():
            self.assertIn(name, entry["example"])
            self.assertTrue(set(entry["next_tools"]) <= routes.keys())
            self.assertTrue(entry["purpose"] and entry["result"])

    def test_unified_cli(self):
        import subprocess
        from research import ROOT
        from yc import ROUTES
        cli = [sys.executable, str(ROOT / "tools/yc.py")]
        for name in ROUTES:
            subprocess.run(cli + [name, "--help"], check=True, stdout=subprocess.PIPE)
        subprocess.run(cli + ["exchange", self.b["title"], "住客特殊需求・收件預檢",
                              "--output", str(self.out)], check=True)
        result = subprocess.check_output(cli + ["decision", "--ideas", str(self.out)])
        self.assertEqual(len(json.loads(result)["ranking"]), 2)
        self.assertNotEqual(subprocess.run(cli + ["decision", "missing"], capture_output=True).returncode, 0)

    def test_startup(self):
        import subprocess
        from research import ROOT
        from startup import startup
        from idea_exchange import load_items
        self.assertRaises(ValueError, startup, "   ")
        self.assertRaises(ValueError, startup, "旅館", 0)
        cmd = [sys.executable, str(ROOT / "tools/yc.py"), "brainstorm", "台灣小型旅館",
               "--full", "--top", "2", "--market", str(ROOT / "sources/market/tw-hotels.json"),
               "--output", str(self.out)]
        subprocess.run(cmd, capture_output=True, check=True)
        report = json.loads((self.out / "research.json").read_bytes())
        items = load_items(self.out / "ideas.json")
        self.assertEqual(len(items), 2)
        self.assertLess(report["tied_for_first"], 5)
        self.assertEqual(report["selected_id"], items[0]["idea_id"])
        self.assertIn("demand", report["research"][items[0]["seed"]])
        self.assertIn("尚缺 2 戶", (self.out / "plan.md").read_text("utf8"))
        self.assertNotEqual(subprocess.run(cmd, capture_output=True).returncode, 0)
