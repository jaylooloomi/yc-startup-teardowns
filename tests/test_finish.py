import json
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
from research import DATA, read
from startup import startup
from workflow_check import check


class Finish(unittest.TestCase):
    def test_error(self):
        p = subprocess.run([sys.executable, str(ROOT / "tools/yc.py"), "--json-errors", "startup",
                            "zzzzxy"], capture_output=True)
        self.assertNotEqual(p.returncode, 0)
        self.assertEqual(json.loads(p.stderr)["error"]["code"], "no_match")

    def test_studies(self):
        cases = read(DATA / "study-patterns.json")
        schema = read(DATA / "study.schema.json")
        for study in read(DATA / "index.json"):
            r = cases[study["slug"]]
            self.assertTrue(all(isinstance(r[k], str) and r[k].strip() for k in schema["required"]))
            self.assertEqual(r["status"], "proposed")
            self.assertIn(r["test"], (ROOT / study["teardown"]).read_text("utf8"))
        report = check()
        self.assertEqual(report["passed"], len(cases))
        self.assertEqual(report["total"], len(cases))

    def test_history(self):
        first = startup("Luminary")
        title = first["items"][0]["title"]
        report = startup("luminary", board=dict(version=1, items={title: dict(state="rejected")}),
                         profile={"founder": {"skills": ["text"]}})
        self.assertNotIn(title, [i["title"] for i in report["items"]])
        for r in report["matrix"]["ranking"]:
            self.assertTrue(r["research_gaps"])
            self.assertIn("founder_fit", r)
        self.assertGreater(len({r["score"] for r in report["matrix"]["ranking"]}), 1)
