import json
import tempfile
import unittest
from pathlib import Path
from shutil import copyfile

from tools.check_consistency import ROOT, check_classifications


class ClassificationTests(unittest.TestCase):
    def test_report_counts(self):
        # Infrastructure, applications, other, unknown, borderline, training, strict combined.
        expected = {"S26": (7, 19, 42, 0, 30, 7, 15),
                    "F26": (13, 24, 31, 0, 29, 8, 23),
                    "W27": (5, 7, 21, 1, 8, 1, 9)}
        for batch, totals in expected.items():
            path = ROOT / "data/classifications" / (batch + ".json")
            rows = json.loads(path.read_text(encoding="utf8"))
            roles = [r["agent_role"] for r in rows]
            counts = [roles.count(k) for k in ("infrastructure", "application", "other", "unknown")]
            self.assertEqual((*counts, sum(r["borderline"] for r in rows),
                              sum(r["training_supplier"] is True for r in rows),
                              sum(not r["borderline"] and r["agent_role"] in
                                  ("infrastructure", "application") for r in rows)), totals)
            for row in rows:
                self.assertIn(row["source_url"], (ROOT / row["report"]).read_text(encoding="utf8"))

    def test_bad_records(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            for name in ("schemas/company-classification.schema.json", "reports/W27-agent-infra.md"):
                (root / name).parent.mkdir()
                copyfile(ROOT / name, root / name)
            path = root / "data/classifications/W27.json"
            path.parent.mkdir(parents=True)
            row = json.loads((ROOT / path.relative_to(root)).read_text(encoding="utf8"))[0]

            def errors(rows):
                path.write_text(json.dumps(rows), encoding="utf8")
                issues = []
                check_classifications(root, {}, {"W27": {row["slug"]}}, issues)
                return issues

            self.assertFalse(errors([row]))
            self.assertTrue(errors([row, row]))
            for key, value in {"agent_role": "ai", "as_of": "2026-02-30", "borderline": 1,
                               "industry": "typo", "training_supplier": "no", "batch": "F26",
                               "source_url": "wrong", "report": "../bad.md", "extra": 1}.items():
                with self.subTest(key=key):
                    self.assertTrue(errors([{**row, key: value}]))
