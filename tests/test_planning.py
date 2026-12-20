import unittest

from tools.economics import scenario


class Planning(unittest.TestCase):
    def test_economics(self):
        costs = dict(acquisition_twd=3000, new_accounts=3, monthly_churn_bps=500,
                     fixed_monthly_twd=1000, variable_per_account_twd=100)
        p = dict(finance=costs, price_twd=500, target_mrr_twd=2001)
        r = scenario(p, 1000)
        self.assertEqual(r["target_accounts"], 5)
        self.assertEqual(r["gross_ltv_twd"], 8000)
        self.assertEqual(r["steady_break_even_accounts"], 3)
        self.assertEqual(r["monthly_surplus_twd"], 750)
        self.assertEqual(r["setup_plus_acquisition_payback_months"], 8)
        costs["new_accounts"] = 0
        self.assertIsNone(scenario(p)["cac_twd"])
        costs.update(monthly_churn_bps=0, variable_per_account_twd=600)
        self.assertIsNone(scenario(p)["gross_ltv_twd"])
        self.assertIsNone(scenario(p)["steady_break_even_accounts"])
        costs["monthly_churn_bps"] = 10001
        with self.assertRaises(ValueError):
            scenario(p)

    def test_personalization(self):
        from tools.personalize import personalize, validate, requirements
        t = requirements("對帳異常清單", "會計助理", [{"industry": "finance"}])
        self.assertEqual(personalize(70, {}, t)["priority"], 70)
        self.assertGreater(personalize(70, {"skills": ["data"], "contacts": ["會計"]}, t)["priority"], 70)
        self.assertLess(personalize(70, {"skills": ["audio"]}, t)["priority"], 70)
        with self.assertRaises(ValueError):
            validate({"skills": ["typo"]})

    def test_tracking(self):
        from tools.tracker import compare
        def state(title, price, version=1):
            return dict(version=version, weights={}, rows={title: dict(rank=1, score=80, price=price)})
        old = state("A", 10)
        self.assertFalse(list(compare(old, old)))
        self.assertEqual([r["status"] for r in compare(old, state("B", 10))], ["added", "removed"])
        change, = compare(old, state("A", 20))
        self.assertEqual(change["rank_gain"], 0)
        changed, = compare(old, state("A", 20, 2))
        self.assertNotIn("rank_gain", changed)

    def test_missing_and_incorrect_references(self):
        from tools.benchmark import CASES, grade
        answers = {r["id"]: {k: r[k] for k in ("value", "source", "as_of")} for r in CASES}
        self.assertEqual(grade(answers)["success_pct"], 100)
        missing = next(c["id"] for c in CASES if c["value"] is None)
        del answers[missing]["value"]
        answers[CASES[0]["id"]]["source"] = "unrelated"
        self.assertEqual(grade(answers)["passed"], len(CASES)-2)

    def test_profile_and_finance_commands(self):
        import subprocess
        import json
        import sys
        from tools.research import ROOT
        def run(cmd, profile):
            return json.loads(subprocess.check_output([sys.executable, "tools/yc.py", cmd,
                              "docs/founder-" + profile + ".json", "--top", "1"], cwd=ROOT))["items"][0]
        baseline = run("finance", "example")
        personal = run("plan", "personalized")
        self.assertEqual(personal["finance"]["cac_twd"], baseline["cac_twd"])
        self.assertGreater(personal["founder_fit"]["delta"], 0)
        self.assertEqual(personal["finance"]["target_accounts"], personal["scenario"]["accounts"])

    def test_exact_vendor_over_module(self):
        from tools.benchmark import CASES, select_result
        case = next(c for c in CASES if c["query"] == "Jobdone")
        base = dict(name="Jobdone", price_twd=None, source="product", as_of="2026-12-20")
        module = dict(base, name="Jobdone 施工日誌", source="module")
        self.assertEqual(select_result(case, [module, base])["source"], "product")
        with self.assertRaises(ValueError):
            select_result(case, [base, base])
