#!/usr/bin/env python3
"""Apply the predeclared Plyxl thresholds to a filled-in timing record. No network access."""
import argparse
import csv
import json
import statistics
import sys
from pathlib import Path

REQUIRED_PAIRS = 10
MIN_REDUCTION = 0.25
CONDITIONS = ("baseline", "single")


def analyze(rows):
    pairs = {}
    for row in rows:
        condition = row["condition"].strip()
        if condition not in CONDITIONS:
            raise ValueError(f"unknown condition {condition!r}")
        seconds, errors = row["seconds"].strip(), row["discrepancies"].strip()
        if not seconds or not errors:
            continue
        value = (float(seconds), int(errors))
        if value[0] <= 0 or value[1] < 0:
            raise ValueError(f"invalid measurement for {row['order_id']}")
        slot = pairs.setdefault(row["order_id"].strip(), {})
        if condition in slot:
            raise ValueError(f"duplicate {condition} row for {row['order_id']}")
        slot[condition] = value
    complete = {k: v for k, v in pairs.items() if len(v) == 2}
    result = {"complete_pairs": len(complete), "required_pairs": REQUIRED_PAIRS}
    if len(complete) < REQUIRED_PAIRS:
        result["status"] = "inconclusive"
        result["reason"] = "fewer complete pairs than required"
        return result
    base = statistics.median(v["baseline"][0] for v in complete.values())
    single = statistics.median(v["single"][0] for v in complete.values())
    base_err = sum(v["baseline"][1] for v in complete.values())
    single_err = sum(v["single"][1] for v in complete.values())
    reduction = (base - single) / base
    passed = reduction >= MIN_REDUCTION and single_err <= base_err
    result.update({
        "median_seconds_baseline": base, "median_seconds_single": single,
        "median_reduction": round(reduction, 4), "threshold": MIN_REDUCTION,
        "discrepancies_baseline": base_err, "discrepancies_single": single_err,
        "guardrail_met": single_err <= base_err, "status": "passed" if passed else "failed",
    })
    return result


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("record", type=Path)
    args = parser.parse_args(argv)
    with args.record.open(encoding="utf-8-sig", newline="") as stream:
        try:
            result = analyze(csv.DictReader(stream))
        except (ValueError, KeyError) as exc:
            parser.error(str(exc))
    print(json.dumps(result, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
