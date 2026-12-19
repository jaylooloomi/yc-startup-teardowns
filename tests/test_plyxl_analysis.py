"""Decision-logic tests for the Plyxl analysis. Numbers are synthetic, not experiment results."""
import importlib.util
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "experiments" / "plyxl-single-job-record" / "analyze.py"
SPEC = importlib.util.spec_from_file_location("plyxl_analyze", SCRIPT)
plyxl = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(plyxl)


def rows(base_s, single_s, base_err=0, single_err=0, n=10):
    out = []
    for i in range(n):
        out.append({"order_id": f"T{i}", "condition": "baseline", "seconds": str(base_s), "discrepancies": str(base_err)})
        out.append({"order_id": f"T{i}", "condition": "single", "seconds": str(single_s), "discrepancies": str(single_err)})
    return out


class PlyxlAnalysisTests(unittest.TestCase):
    def test_pass_at_threshold(self):
        self.assertEqual(plyxl.analyze(rows(100, 75))["status"], "passed")

    def test_fail_below_threshold(self):
        self.assertEqual(plyxl.analyze(rows(100, 76))["status"], "failed")

    def test_fail_when_guardrail_broken(self):
        result = plyxl.analyze(rows(100, 50, base_err=0, single_err=1))
        self.assertEqual(result["status"], "failed")
        self.assertFalse(result["guardrail_met"])

    def test_inconclusive_when_incomplete(self):
        self.assertEqual(plyxl.analyze(rows(100, 50, n=9))["status"], "inconclusive")

    def test_blank_template_is_inconclusive(self):
        result = subprocess.run([sys.executable, str(SCRIPT), str(SCRIPT.parent / "record.csv")],
                                capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn('"inconclusive"', result.stdout)

    def test_rejects_bad_rows(self):
        bad = rows(100, 50)
        bad.append(dict(bad[0]))
        with self.assertRaises(ValueError):
            plyxl.analyze(bad)
        with self.assertRaises(ValueError):
            plyxl.analyze([{"order_id": "x", "condition": "other", "seconds": "1", "discrepancies": "0"}])


if __name__ == "__main__":
    unittest.main()
