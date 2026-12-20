import contextlib
from datetime import date
import io
import unittest
from unittest.mock import patch

from tools import research as r
from tools import radar_digest as radar


class ResearchTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows = list(r.records())

    def test_new_sample(self):
        selected = list(r.sample())
        keys = [(x["batch"], x["slug"]) for x in selected]
        self.assertEqual(510, len(set(keys)))
        for b in r.TARGETS:
            self.assertEqual([s for batch, s in keys if batch == b],
                             [x["slug"] for x in self.rows if x["batch"] == b])

    def test_baseline(self):
        self.assertEqual([680, 90, 169, 419, 2, 220, 28, 143], r.counts(self.rows))
        for field, unknown in (("industry", 3), ("customer", 79), ("revenue_model", 501)):
            self.assertTrue(all(row[field] is not None for row in self.rows))
            self.assertEqual(unknown, sum(row[field] == "unknown" for row in self.rows))
        self.assertEqual(680, len({x["slug"] for x in self.rows}))

    def test_commercial_evidence(self):
        from tools import commercial_report
        records = r.read(r.ROOT / "sources/commercial/2026-12-20.json")["items"]
        rows = {x["slug"]: x for x in self.rows}
        self.assertEqual(len(records), len({x["slug"] for x in records}))
        self.assertEqual(663, sum("scope" not in x for x in records))
        self.assertEqual(184, sum("customer" in x for x in records))
        for item in records:
            row = rows[item["slug"]]
            self.assertEqual(item.get("revenue_model", "unknown"), row["revenue_model"])
            if "pricing_source" in item:
                self.assertTrue(item["pricing_source"].startswith("https://"))
            if row["revenue_model"] != "unknown":
                self.assertTrue(item["pricing_source"] and item["pricing_note"])
            if "customer" in item:
                self.assertEqual(item["customer"], row["customer"])
                if item["customer"] != "unknown":
                    self.assertTrue(item["customer_source"] and item["customer_note"])
        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            commercial_report.report()
        self.assertEqual(output.getvalue(), (r.ROOT / "reports/commercial.md").read_text(encoding="utf8"))

    def test_filter_and_markdown(self):
        selected = [x for x in self.rows if r.matches(x, {"batch": "W26", "borderline": "false"})]
        self.assertEqual(41, len(selected))
        text = io.StringIO()
        with contextlib.redirect_stdout(text):
            r.report(selected)
        self.assertIn("|W26|198|130|41|", text.getvalue())

    def test_blinding_and_missing(self):
        answer = r.blind(self.rows)
        self.assertEqual(set(answer[0]), {"slug", "batch", "source_url", "review"})
        with self.assertRaises(ValueError):
            r.compare(self.rows, answer)
        for a, row in zip(answer, self.rows):
            a["review"] = row["agent_role"]
        with self.assertRaises(ValueError):
            r.compare(self.rows, answer[:-1])
        with self.assertRaises(ValueError):
            r.compare(self.rows, answer + [answer[0]])
        self.assertTrue(all(x["within_threshold"] for x in r.compare(self.rows, answer).values()))
        rows = [x for x in self.rows if x["batch"] == "W26"]
        other = r.blind(rows)
        for x in other:
            x["review"] = "other"
        stats = r.compare(rows, other)["W26"]
        self.assertFalse(stats["within_threshold"])
        self.assertEqual(10, stats["matrix"]["infrastructure"]["other"])
        self.assertEqual(28, len(stats["differences"]))

    def test_published_tables(self):
        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            r.report(self.rows)
        self.assertEqual(output.getvalue(), (r.ROOT / "reports/cohorts.md").read_text(encoding="utf8"))
        template = (r.ROOT / "tools/dashboard.html").read_text(encoding="utf8")
        page = (r.ROOT / "reports/dashboard.html").read_text(encoding="utf8")
        self.assertEqual(template.replace("/*DATA*/", r.json.dumps(self.rows).replace("<", r"\u003c")), page)

    def test_radar_dates(self):
        d = date(2026, 12, 20)
        self.assertEqual([d], list(radar.days_since(d, d)))
        self.assertFalse(radar.days_since(date(2000, 1, 1), date(2000, 1, 2)))

    def test_radar_diff(self):
        key = ("名單", "W26", "example")
        text = io.StringIO()
        d = date(2026, 12, 20)
        with patch.object(radar, "snapshot", side_effect=[{key: "old"}, {key: "new"}]), contextlib.redirect_stdout(text):
            radar.digest(d, d, "a", "b")
        self.assertIn("old → new", text.getvalue())
