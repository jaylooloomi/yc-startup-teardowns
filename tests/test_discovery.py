import json
from pathlib import Path
import subprocess
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]


def query(*args):
    return json.loads(subprocess.check_output(
        [sys.executable, "tools/yc.py", *args], cwd=ROOT))["items"]


class Discovery(unittest.TestCase):
    def test_lookup(self):
        for q, title in (("客人抱怨", "客服工單分流"), ("帳對不起來", "對帳異常清單"),
                         ("hotel handover", "房務交班清單"), ("atlia", "房務交班清單")):
            r = query("semantic", q)[0]
            self.assertEqual(r["title"], title)
            self.assertTrue(r["examples"][0]["url"].startswith("https://www.ycombinator.com/"))
        self.assertEqual(query("semantic", "zzzzqqqq"), [])

    def test_generation(self):
        ideas = query("ideas", "房務交班清單")
        self.assertEqual(len({i["title"] for i in ideas}), 5)
        self.assertEqual(len({i["mvp"] for i in ideas}), 5)
        for i in ideas:
            self.assertEqual(i["status"], "proposed")
            self.assertTrue(i["examples"] and i["alternatives"] and i["stop"])
        self.assertFalse(query("ideas", "zzzzqqqq"))
