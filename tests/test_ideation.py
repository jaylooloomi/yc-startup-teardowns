import json
from pathlib import Path
import subprocess
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]


def ask(*args):
    return json.loads(subprocess.check_output(
        [sys.executable, "tools/yc.py", *args], cwd=ROOT))["items"]


class Ideation(unittest.TestCase):
    def test_daily(self):
        one = ask("daily", "2026-12-20")
        self.assertEqual(one, ask("daily", "2026-12-20"))
        self.assertEqual(len(one), 3)
        two = ask("daily", "2026-12-21")
        self.assertEqual(len({r["seed"] for r in one + two}), 6)
        for r in one:
            self.assertTrue(r["examples"] and r["test"] and r["status"] == "proposed")
