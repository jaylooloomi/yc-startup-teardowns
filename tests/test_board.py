from pathlib import Path
import tempfile
import unittest

from tools.board import change, load


class Board(unittest.TestCase):
    def test_roundtrip(self):
        with tempfile.TemporaryDirectory() as folder:
            file = Path(folder) / "board.json"
            change(file, "提案", "saved", 5, "訪談中")
            change(file, "提案", "rejected", note="暫停")
            self.assertEqual(load(file)["提案"]["state"], "rejected")
            change(file, "提案", "active")
            self.assertEqual(load(file)["提案"]["note"], "暫停")
            with self.assertRaises(ValueError):
                change(file, "提案", rating=6)
            self.assertEqual(load(file)["提案"]["rating"], 5)
