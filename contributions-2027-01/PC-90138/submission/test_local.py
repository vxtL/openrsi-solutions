"""Self-contained regression tests for the PC-90138 certificate checker."""

import runpy, unittest, json, itertools
from pathlib import Path
from fractions import Fraction as F

root = Path(__file__).resolve().parent

ent = runpy.run_path(str(root / "check.py"))

class Test(unittest.TestCase):

    def test_pairs(self):
        state = ent["read"](root / "w.json")
        out = ent["check"](state)
        self.assertEqual(out["purity"], "13/25")
        self.assertFalse(out["accepted"])
        self.assertTrue(0 <= F(24, 25) - F(out["score_lower"]) < F(1, 10**14))
        v = [[int(i in [0, 10, 20, 30]), 0] for i in range(32)]
        out = ent["check"](v)
        self.assertEqual(out["purity"], "1/4")
        self.assertFalse(out["accepted"])
        self.assertTrue(0 <= 2 - F(out["score_lower"]) < F(1, 10**14))

    def test_paired_max(self):
        sep = ent["separates"]
        for x, y in [(F(1, 4), F(2)), (F(1), F(0))]:
            self.assertFalse(sep(x, y))
            self.assertTrue(sep(x, y + F(1, 10**10)))
        for a, b, c in [(4, 3, 1), (7, 0, 0), (22, 4, 17), (5, 1, 2), (0, 1, 2)]:
            t = a * a + 2 * b * b + c * c
            p = F(a**4 + 2 * b**4 + c**4, t * t)
            score = F(8 * b * b * (a + c) ** 2, t * t)
            self.assertFalse(sep(p, score))

    def test_repeated_spectrum(self):
        p = [1, -4, 6, -4, 1]
        for x, n in [(0, 4), (1, 0), (2, 0)]:
            self.assertEqual(ent["above"](p, x, 1), n)

if __name__ == "__main__":
    unittest.main()
