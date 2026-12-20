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
