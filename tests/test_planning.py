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
