import json
from pathlib import Path
import subprocess
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]


def query(*args):
    return json.loads(subprocess.check_output(
        [sys.executable, "tools/yc.py", *args], cwd=ROOT))["items"]


class Discovery(unittest.TestCase):
    def test_lookup(self):
        for q, title in (("客人抱怨", "客服工單分流"), ("帳對不起來", "對帳異常清單"),
                         ("hotel handover", "房務交班清單"), ("atlia", "房務交班清單")):
            r = query("semantic", q)[0]
            self.assertEqual(r["title"], title)
            self.assertTrue(r["examples"][0]["url"].startswith("https://www.ycombinator.com/"))
        self.assertEqual(query("semantic", "zzzzqqqq"), [])

    def test_generation(self):
        ideas = query("ideas", "房務交班清單")
        self.assertEqual(len({i["title"] for i in ideas}), 5)
        self.assertEqual(len({i["mvp"] for i in ideas}), 5)
        for i in ideas:
            self.assertEqual(i["status"], "proposed")
            self.assertTrue(i["examples"] and i["alternatives"] and i["stop"])
        self.assertFalse(query("ideas", "zzzzqqqq"))

    def test_transfer(self):
        items = query("transfer", "房務交班清單", "診所")
        self.assertTrue(items)
        for item in items:
            self.assertEqual(item["source_sector"], "旅宿")
            self.assertEqual(item["target_sector"], "醫療")
            self.assertTrue(item["source_examples"] and item["target_examples"])
            self.assertIn("合成", item["constraint"])

    def test_concept_coverage(self):
        data = ROOT / "data"
        def read(name):
            return json.loads((data / name).read_text(encoding="utf8"))
        concepts = read("concepts.json")
        self.assertEqual(set(concepts), {t["title"] for t in read("opportunity-rules.json")["topics"]})
        self.assertEqual({c["sector"] for c in concepts.values()}, set(read("transfer-sectors.json")))
        self.assertEqual({c["pattern"] for c in concepts.values()}, set(read("idea-patterns.json")))

    def test_public_signals(self):
        from datetime import date
        rows = query("demand", "*", "--limit", "100")
        self.assertEqual(len(rows), 100)
        self.assertTrue(any(r["evidence"] == "unknown" for r in rows))
        for row in rows:
            self.assertEqual(row["total_threads"], len({s["url"] for s in row["signals"]}))
            for signal in row["signals"]:
                self.assertLessEqual(date.fromisoformat(signal["date"]), date.fromisoformat(row["as_of"]))
        self.assertEqual(query("demand", "客服工單分流")[0]["direct_threads"], 2)
        self.assertEqual(query("demand", "房務交班清單")[0]["evidence"], "indirect")

    def test_duplicates(self):
        rows = query("dedup", "住客特殊需求・收件預檢|住客特殊需求 收件預檢|客訴|zzzzqqqq")
        self.assertEqual([i["status"] for i in rows], ["existing", "duplicate", "review", "unmatched"])
        self.assertEqual(query("dedup", "客訴|客人抱怨")[1]["related_inputs"], ["客訴"])
        pairs = query("dedup", "*", "--limit", "100")
        self.assertTrue(pairs)
        for p in pairs:
            self.assertNotEqual(p["left"], p["right"])
            self.assertEqual(p["left"].split("・")[1], p["right"].split("・")[1])
            self.assertTrue(p["reasons"])
