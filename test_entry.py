import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

import main

HERE = Path(__file__).resolve().parent


class TestLine(unittest.TestCase):
    def test_length_and_single_line(self):
        self.assertTrue(1 <= len(main.LINE) <= 200)
        self.assertNotIn("\n", main.LINE)
        self.assertEqual(main.LINE, main.LINE.strip())

    def test_anchors(self):
        low = main.LINE.lower()
        for word in ("force-push", "main", "friday"):
            self.assertIn(word, low)

    def test_writes_file(self):
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp) / "out" / "entry.txt"
            env = dict(os.environ, ENTRY_OUTPUT=str(target))
            res = subprocess.run([sys.executable, str(HERE / "main.py")],
                                 env=env, capture_output=True, text=True, check=True)
            self.assertEqual(target.read_text(encoding="utf-8"), main.LINE)
            self.assertEqual(res.stdout.strip(), main.LINE)


if __name__ == "__main__":
    unittest.main()
