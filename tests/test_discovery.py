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
