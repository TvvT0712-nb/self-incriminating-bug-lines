import os
import tempfile
import unittest

import main


class EntryLineTest(unittest.TestCase):
    def test_line_within_gate(self):
        line = main.entry_line()
        self.assertTrue(1 <= len(line) <= 200)
        self.assertTrue(line.strip())
        self.assertNotIn("\n", line)

    def test_one_breath_and_turn_at_end(self):
        line = main.entry_line()
        self.assertLessEqual(len(line), 110)
        self.assertGreaterEqual(len(line), 45)

    def test_no_saturated_lane(self):
        low = main.entry_line().lower()
        for word in main.SATURATED:
            self.assertNotIn(word, low)

    def test_winner_beats_every_candidate(self):
        winner = main.entry_line()
        for cand in main.CANDIDATES:
            self.assertGreaterEqual(main.score(winner), main.score(cand))

    def test_write_entry_utf8(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = os.path.join(tmp, "nested", "entry.txt")
            main.write_entry(path)
            with open(path, encoding="utf-8") as fh:
                self.assertEqual(fh.read(), main.entry_line() + "\n")

    def test_deterministic(self):
        self.assertEqual(main.entry_line(), main.entry_line())


if __name__ == "__main__":
    unittest.main()
