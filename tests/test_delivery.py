import json
import sqlite3
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import brief


class Delivery(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.out = Path(folder.name) / "demo"
        self.b = brief.brief("房務交班清單")

    def test_saved(self):
        row = dict.fromkeys("title buyer problem mechanism difference experiment".split(), "換班草案")
        row["references"] = [{"topic": t, "url": "fake"} for t in list(brief.workflows())[:2]]
        doc = brief.markdown(brief.from_idea(row))
        self.assertIn("換班草案", doc)
        self.assertNotIn("fake", doc)
        row["title"] = "<script>"
        self.assertRaises(ValueError, brief.from_idea, row)
