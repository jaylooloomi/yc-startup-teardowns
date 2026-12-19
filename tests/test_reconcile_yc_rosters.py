"""Regression checks for offline YC roster reconciliation."""
import unittest
from pathlib import Path
from unittest.mock import patch

from tools import reconcile_yc_rosters as yc


def row(slug):
    return dict(slug=slug, company=slug, source_url="https://www.ycombinator.com/companies/" + slug)


class ReconcileTest(unittest.TestCase):
    root = Path("fixture")

    def setUp(self):
        self.index = {"as_of": "2026-12-14", "batches": [
            {"batch": "W27", "year": 2027, "count": 2, "path": "W27.json"},
            {"batch": "W20", "year": 2020, "count": 1, "path": "W20.json"},
        ]}
        self.known = {"index.json": self.index, "verified-supplements.json": {"batches": {
            "W27": {"sources": [row("supp")]}}},
            "W27.json": {"batch": "W27", "as_of": "2026-12-14", "sources": [row("a"), row("legacy_name")]},
            "W20.json": {"batch": "W20", "as_of": "2026-12-14", "sources": [row("moved")]}}
        self.input = {"schema_version": 1, "batches": {"W27": {
            "source_url": "https://www.ycombinator.com/companies?batch=Winter%202027",
            "checked_on": "2026-12-18", "sources": [row("a"), row("supp"), row("new"), row("moved")]}}}

    def run_comparison(self, **options):
        with patch.object(yc, "read", side_effect=lambda p: self.known[p.name]):
            return yc.compare(self.root, self.input, **options)["batches"]

    def test_partial_with_addition_move_and_unchecked(self):
        winter, old = self.run_comparison()
        self.assertEqual(winter["matched_count"], 2)
        self.assertEqual(winter["verified_addition_candidates"], [row("new")])
        self.assertEqual(winter["possible_moves"], [{"slug": "moved", "from": ["W20"], "to": "W27"}])
        self.assertIsNone(winter["not_seen"])
        self.assertEqual(old["status"], "not_checked")

    def test_narrow_scope_keeps_out_of_range_index_and_supplement_identities(self):
        self.known["verified-supplements.json"]["batches"]["S21"] = {"sources": [row("other_supp")]}
        self.input["batches"]["W27"]["sources"].append(row("other_supp"))
        reports = self.run_comparison(start=2027, end=2027)
        self.assertEqual([batch["batch"] for batch in reports], ["W27"])
        self.assertEqual(reports[0]["verified_addition_candidates"], [row("new")])
        self.assertEqual(reports[0]["possible_moves"], [
            {"slug": "moved", "from": ["W20"], "to": "W27"},
            {"slug": "other_supp", "from": ["S21"], "to": "W27"},
        ])

    def test_complete_accepts_directory_slash_but_not_profile_url(self):
        batch = self.input["batches"]["W27"]
        batch.update(complete=True, expected_count=4,
                     source_url="https://www.ycombinator.com/companies/?batch=Winter%202027")
        self.assertEqual(self.run_comparison()[0]["status"], "enumerated")
        batch["source_url"] = "https://www.ycombinator.com/companies/a/"
        with self.assertRaises(ValueError):
            self.run_comparison()

    def test_complete_unseen_is_not_a_removal(self):
        self.input["batches"]["W27"].update(complete=True, expected_count=4)
        winter = self.run_comparison()[0]
        self.assertEqual(winter["status"], "enumerated")
        self.assertEqual(winter["not_seen"], ["legacy_name"])
        self.assertEqual(len(self.known["W27.json"]["sources"]), 2)

    def test_duplicate_or_partial_claim_refused(self):
        batch = self.input["batches"]["W27"]
        batch.update(complete=True, expected_count=5)
        with self.assertRaises(ValueError):
            self.run_comparison()
        batch["sources"].append(row("a"))
        with self.assertRaises(ValueError):
            self.run_comparison()

    def test_reject_unofficial_or_mismatched_source(self):
        member = self.input["batches"]["W27"]["sources"][0]
        for url in ("https://www.ycombinator.com.evil.example/companies/a",
                    "https://www.ycombinator.com/companies/b"):
            member["source_url"] = url
            with self.assertRaises(ValueError):
                self.run_comparison()

    def test_alias_and_conflicting_cohorts(self):
        self.input["aliases"] = {"a": "renamed"}
        self.input["batches"]["W20"] = dict(
            source_url="https://www.ycombinator.com/companies",
            checked_on="2026-12-18", sources=[row("renamed")])
        first, second = self.run_comparison()
        self.assertEqual(first["conflicts"][0]["observed_batches"], ["W20", "W27"])
        self.assertFalse(second["verified_addition_candidates"])


if __name__ == "__main__":
    unittest.main()
