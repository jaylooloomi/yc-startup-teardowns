import unittest
from tools.coverage_yc import DATA, PATH, read, records, expanded


class Expansion(unittest.TestCase):
    def test_scope(self):
        rows = read(PATH)
        self.assertEqual(len(rows), 3189)
        self.assertEqual(len({r["directory_slug"] for r in rows}), 3189)
        self.assertEqual(len(list(expanded())), 3223)
        evidence = {r["slug"]: r for r in read(DATA.parent / "sources/commercial/extension.json")["items"]}
        self.assertEqual(len(evidence), 2543)
        original = {r["slug"]: r for r in records()}
        for row in rows:
            if row["layer"] == "sample":
                self.assertLessEqual(original[row["slug"]].items(), row.items())
            else:
                item = evidence[row["slug"]]
                self.assertEqual(row["revenue_model"], item["revenue_model"])
                if row["revenue_model"] != "unknown":
                    self.assertTrue(item["pages"] and item["basis"])
                self.assertTrue(row["rationale"])

    def test_local_evidence(self):
        topics = {t["title"] for t in read(DATA / "opportunity-rules.json")["topics"]}
        rows = read(DATA.parent / "sources/taiwan/2026-12-20.json")["items"]
        for row in rows:
            self.assertTrue(set(row["topics"]) <= topics)
            self.assertTrue(row["source"].startswith("https://"))
            self.assertEqual(bool(row["price_twd"]), bool(row["terms"]))
        top = read(DATA.parent / "reports/opportunity-ranking.json")["topics"][:10]
        covered = {t for row in rows for t in row["topics"]}
        self.assertEqual(covered, topics)
        self.assertTrue(all(t["title"] in covered for t in top))

    def test_studio(self):
        import json
        import subprocess
        import sys
        from tools.research import ROOT
        doc = (ROOT / "docs/index.html").read_text(encoding="utf8")
        rows = json.loads(doc.split("const {rows,profile}=")[1].split(";\n")[0])["rows"]
        self.assertEqual(len(rows), 100)
        for topic in rows:
            for item in [topic, *topic["ideas"]]:
                self.assertTrue(item["prd"].startswith("# " + item["title"]))
                self.assertEqual(item["prd"].count("- [ ] T"), 6)
        self.assertEqual(len({idea["title"] for r in rows for idea in r["ideas"]}), 500)
        self.assertTrue(all(r["local_competition"]["candidates"] for r in rows))
        self.assertTrue(all(r["countercase"]["title"] == r["title"] for r in rows))
        raw = subprocess.check_output([sys.executable, "tools/yc.py", "evidence", "resend"], cwd=ROOT)
        self.assertIn("https://resend.com/pricing", json.loads(raw)["items"][0]["pages"])
