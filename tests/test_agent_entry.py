import json
import re
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class Entry(unittest.TestCase):
    def test_entry(self):
        for name in ("llms.txt", "AGENTS.md"):
            for link in re.findall(r"\]\(([^)]+)\)", (ROOT / name).read_text(encoding="utf8")):
                self.assertTrue((ROOT / link).exists(), link)
        for args in ("--list-batches", "--batch W27 --catalog"):
            result = subprocess.check_output([sys.executable, "tools/find_source.py", *args.split()], cwd=ROOT)
            self.assertTrue(json.loads(result))
