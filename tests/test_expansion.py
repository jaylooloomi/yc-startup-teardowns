import unittest
from tools.coverage_yc import DATA, PATH, read, records, expanded


class Expansion(unittest.TestCase):
    def test_scope(self):
        rows = read(PATH)
        self.assertEqual(len(rows), 3189)
        self.assertEqual(len({r["directory_slug"] for r in rows}), 3189)
        self.assertEqual(len(list(expanded())), 3223)
        original = {r["slug"]: r for r in records()}
        for row in rows:
            if row["layer"] == "sample":
                self.assertLessEqual(original[row["slug"]].items(), row.items())
            else:
                self.assertIsNone(row["revenue_model"])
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
        self.assertTrue(all(t["title"] in covered for t in top))
