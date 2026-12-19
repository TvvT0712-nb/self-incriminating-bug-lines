import os
import tempfile
import unittest

import main

WINNER = (
    "Dentist app put my smile on its waiting-room poster "
    "after I left five stars for a free toothbrush"
)


class EntryLineTest(unittest.TestCase):
    def test_winner_unchanged(self):
        self.assertEqual(main.entry_line(), WINNER)

    def test_line_within_gate(self):
        line = main.entry_line()
        self.assertTrue(45 <= len(line) <= 110)
        self.assertTrue(line.strip())
        self.assertNotIn("\n", line)

    def test_no_saturated_lane(self):
        low = main.entry_line().lower()
        for word in main.SATURATED:
            self.assertNotIn(word, low)

    def test_winner_beats_every_candidate(self):
        ranked = main.ranked_candidates()
        self.assertEqual(ranked[0], (main.score(WINNER), WINNER))
        self.assertGreater(ranked[0][0], ranked[1][0])
        for cand in main.CANDIDATES:
            self.assertGreaterEqual(main.score(WINNER), main.score(cand))

    def test_breakdown_sums_to_score(self):
        for cand in main.CANDIDATES:
            self.assertEqual(
                sum(main.score_breakdown(cand).values()),
                main.score(cand),
            )

    def test_ranked_is_sorted_and_complete(self):
        ranked = main.ranked_candidates()
        self.assertEqual(len(ranked), len(main.CANDIDATES))
        self.assertEqual(
            [points for points, _ in ranked],
            sorted((points for points, _ in ranked), reverse=True),
        )

    def test_write_entry_utf8(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = os.path.join(tmp, "nested", "entry.txt")
            main.write_entry(path)
            with open(path, encoding="utf-8") as fh:
                self.assertEqual(fh.read(), WINNER + "\n")

    def test_deterministic(self):
        self.assertEqual(main.entry_line(), main.entry_line())


if __name__ == "__main__":
    unittest.main()
