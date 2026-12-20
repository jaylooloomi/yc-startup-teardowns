"""Monthly, steady-state scenario in TWD. Round only display values."""
from fractions import Fraction
from math import ceil


def scenario(profile, setup=0):
    inputs = profile.get("finance")
    if not isinstance(inputs, dict):
        raise ValueError("finance assumptions required")
    for key in ("acquisition_twd", "new_accounts", "fixed_monthly_twd",
                "variable_per_account_twd", "monthly_churn_bps"):
        if type(inputs.get(key)) is not int or inputs[key] < 0:
            raise ValueError(f"expected nonnegative integer: {key}")
    for key in ("price_twd", "target_mrr_twd"):
        if type(profile.get(key)) is not int or profile[key] <= 0:
            raise ValueError(f"expected positive integer: {key}")
    churn = Fraction(inputs["monthly_churn_bps"], 10000)
    if churn > 1:
        raise ValueError("monthly_churn_bps exceeds 10000")
    price = profile["price_twd"]
    accounts = ceil(Fraction(profile["target_mrr_twd"], price))
    gross = price - inputs["variable_per_account_twd"]
    fixed = inputs["fixed_monthly_twd"]
    new = inputs["new_accounts"]
    cac = Fraction(inputs["acquisition_twd"], new) if new else None
    ltv = gross / churn if churn else None
    contribution = gross - churn * cac if new else (gross if not churn else None)
    profit = accounts * contribution - fixed if contribution is not None else None

    def display(x):
        return round(float(x), 2) if x is not None else None

    return dict(status="hypothetical", inputs=inputs, price_twd=price, target_accounts=accounts,
                gross_margin_pct=display(100 * gross / price), gross_per_account_twd=gross,
                cac_twd=display(cac), gross_ltv_twd=display(ltv),
                ltv_to_cac=display(ltv / cac) if cac and churn else None,
                simple_cac_payback_months=display(cac / gross) if new and gross > 0 else None,
                steady_break_even_accounts=ceil(fixed / contribution) if contribution and contribution > 0 else None,
                monthly_surplus_twd=display(profit),
                setup_plus_acquisition_payback_months=ceil((setup + accounts * cac) / profit)
                if new and profit and profit > 0 else None)
