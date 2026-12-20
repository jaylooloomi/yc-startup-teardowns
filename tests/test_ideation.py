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

    def test_embedding_cache(self):
        import os
        import tempfile
        from unittest.mock import patch
        from tools import local_ai as ai
        with tempfile.TemporaryDirectory() as tmp, patch.dict(os.environ, YC_VECTOR_CACHE=tmp):
            with patch.object(ai, "embed", return_value=[[0, 1]]) as encode:
                for digest in ("a", "a", "b"):
                    self.assertEqual(ai.index("model", digest, ["a"], 2), [[0, 1]])
                self.assertEqual(encode.call_count, 2)
            with self.assertRaises(ValueError):
                ai.unit([0, 0])
            with patch.object(ai, "request", return_value={"models": [{"name":"model:cloud"}]}):
                with self.assertRaises(ValueError):
                    ai.installed("model:cloud")

    def test_generated_content(self):
        script = """
from local_ai import FIELDS, accepted
used = set()
item = dict.fromkeys(FIELDS, "顧客")
item.update(title="交接提醒", mechanism="匯入記錄後列出未完成事項", stop="少於 3 人採用")
assert accepted(item, used)
assert not accepted(item, used)
assert not accepted(dict(item, title="改名"), used)
assert not accepted(dict(item, title="https://example.com"), set())
assert not accepted(dict(item, experiment="missing"), set())
"""
        subprocess.run([sys.executable, "-c", script], cwd=ROOT / "tools", check=True)
