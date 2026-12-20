import unittest

from tools import opportunities as o


class OpportunityTests(unittest.TestCase):
    def setUp(self):
        self.config = o.read(o.CONFIG)
        self.rows = list(o.records())

    def test_limits_and_missing(self):
        w = self.config["weights"]
        for value, expected in [(1, 0), (5, 100), (None, None)]:
            self.assertEqual(o.score(dict.fromkeys(o.KEYS, value), w)["score"], expected)
        partial = dict.fromkeys(o.KEYS)
        partial["payment"] = 5
        self.assertEqual(o.score(partial, w), {"score": 62.5, "coverage": 25})
        w["payment"] = 0
        self.assertIsNone(o.score(partial, w)["score"])

    def test_invalid_config_and_duplicate(self):
        with self.assertRaises(ValueError):
            o.rank(self.rows[:1] * 2, self.config)
        self.config["weights"] = dict.fromkeys(o.KEYS, 0)
        with self.assertRaises(ValueError):
            o.rank(self.rows, self.config)

    def test_assignment_and_density(self):
        r = o.rank(self.rows, self.config)
        members = [s for t in r["topics"] for s in t["members"]]
        self.assertEqual(len(set(members)), len(members))
        self.assertEqual(len(self.rows), len(r["companies"]))
        self.assertNotIn("aviern", members)
        self.assertEqual([o.space(n) for n in (2, 3, 6, 11, 21)], [5, 4, 3, 2, 1])
        self.assertEqual(len(r["topics"]), 100)
        self.assertEqual(len(self.rows), 3223)
        self.assertTrue(all(t["members"] for t in r["topics"]))
        self.config["weights"] = dict.fromkeys(o.KEYS, 0)
        self.config["weights"]["taiwan"] = 100
        custom = o.rank(self.rows, self.config)
        self.assertEqual(custom["topics"][0]["score"], 100)
        self.assertNotEqual(custom["topics"][0]["title"], r["topics"][0]["title"])

    def test_outputs(self):
        result = o.rank(self.rows, self.config)
        base = o.ROOT / "reports/opportunity-ranking"
        self.assertEqual(o.read(base.with_suffix(".json")), result)
        for ext, method in [(".md", o.markdown), (".html", o.html)]:
            self.assertEqual(base.with_suffix(ext).read_text(encoding="utf8"), method(result))
        self.assertNotIn("</script><img", o.html({"title": "</script><img"}))
