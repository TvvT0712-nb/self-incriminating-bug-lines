import os
import tempfile
import unittest

import main


class EntryTests(unittest.TestCase):
    def test_line_gate(self):
        line = main.entry_line()
        self.assertTrue(1 <= len(line) <= 200)
        self.assertEqual(line, line.strip())
        self.assertNotIn("\n", line)

    def test_turn_lands_last(self):
        # The blunder must be revealed by the final word.
        self.assertTrue(main.entry_line().endswith("'Mom'"))

    def test_writes_utf8(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = os.path.join(tmp, "nested", "entry.txt")
            main.write_entry(path)
            with open(path, encoding="utf-8") as fh:
                self.assertEqual(fh.read(), main.entry_line() + "\n")


if __name__ == "__main__":
    unittest.main()
