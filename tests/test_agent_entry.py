import json
import re
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class Entry(unittest.TestCase):
    def test_entry(self):
        for name in ("llms.txt", "AGENTS.md"):
            for link in re.findall(r"\]\(([^)]+)\)", (ROOT / name).read_text(encoding="utf8")):
                self.assertTrue((ROOT / link).exists(), link)
        for args in ("--list-batches", "--batch W27 --catalog"):
            result = subprocess.check_output([sys.executable, "tools/find_source.py", *args.split()], cwd=ROOT)
            self.assertTrue(json.loads(result))

    def query(self, *args):
        return json.loads(subprocess.check_output([sys.executable, "tools/yc.py", *args], cwd=ROOT))

    def test_queries(self):
        self.assertEqual(self.query("compare", "plyxl", "operon")["total"], 2)
        self.assertGreater(self.query("search", "customer support")["total"], 0)
        self.assertEqual(len(self.query("opportunities", "--solo", "--top", "1")["items"]), 1)
        for row in self.query("trends", "--year", "2026")["items"]:
            self.assertEqual(row["assessed"], sum(row["roles"].values()))

    def test_graph(self):
        rows = self.query("graph", "atlia")["items"]
        self.assertTrue(any(r.get("hypothesis") for r in rows))
        self.assertTrue(any("atlia" in r.get("unverified_candidates", []) for r in rows))

    def test_plan(self):
        import tempfile
        example = ROOT / "docs/founder-example.json"
        plans = self.query("plan", str(example))["items"]
        self.assertEqual(len(plans), 10)
        for row in plans:
            self.assertTrue(row["local_competition"]["candidates"])
            self.assertLessEqual(row["assumed_cash_twd"], 50000)
            self.assertLessEqual(row["estimated_person_days"], 20)
            self.assertEqual(row["scenario"]["accounts"], 51)
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "limited.json"
            path.write_text(json.dumps(dict(json.loads(example.read_text()), budget_twd=1)))
            self.assertEqual(self.query("plan", str(path))["total"], 0)
