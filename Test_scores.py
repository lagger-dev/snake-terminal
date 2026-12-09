import tempfile
import unittest
from pathlib import Path
import scores


class ScoreTests(unittest.TestCase):
    def test_keeps_top_five(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "s.json"
            for s in (10, 50, 30, 70, 20, 90, 5):
                board, _ = scores.add(s, p)
            self.assertEqual(board, [90, 70, 50, 30, 20])

    def test_place(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "s.json"
            for s in (40, 50, 60, 70, 80):
                scores.add(s, p)
            _, place = scores.add(100, p)
            self.assertEqual(place, 1)
            _, place = scores.add(1, p)
            self.assertIsNone(place)

    def test_broken_file_is_empty(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "s.json"
            p.write_text("не json", encoding="utf-8")
            self.assertEqual(scores.load(p), [])


if __name__ == "__main__":
    unittest.main()
