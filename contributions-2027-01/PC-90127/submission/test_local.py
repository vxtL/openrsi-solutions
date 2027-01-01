"""Self-contained regression tests for the PC-90127 certificate checker."""

import runpy, unittest, json, itertools
from pathlib import Path
from fractions import Fraction as F

root = Path(__file__).resolve().parent

ising = runpy.run_path(str(root / "check.py"))

class Test(unittest.TestCase):

    def test_sturm(self):
        cmp = ising["compare"]
        self.assertEqual(cmp([0, 1], [0, 0, 0, 1]), 0)
        self.assertEqual(cmp([0, 0, -1, 2], [0, 1]), 1)
        self.assertEqual(cmp([-1, 0, 2], [1, 0, -4, 0, 4]), 0)
        self.assertEqual(cmp([-1, 0, 2], [-2, 0, 3]), -1)
        self.assertEqual(cmp([-1, 0, 2], [-(10**32) + 1, 0, 2 * 10**32]), 1)

    def test_cover(self):
        s = ising["read"](root / "parallel.json")
        out = ising["check"](s)
        self.assertEqual((out["trivial"], out["first_zero_cover_vs_base"]), (False, "EARLIER"))
        self.assertEqual(out["base"], [-13, 0, 30])
        s["edges"][0][-1] = [0, 2, 1]
        out = ising["check"](s)
        self.assertEqual((out["trivial"], out["first_zero_cover_vs_base"]), (True, "EQUAL"))
        s["edges"][0][-1] = [0, 1, 1]
        with self.assertRaises(ValueError):
            ising["check"](s)

if __name__ == "__main__":
    unittest.main()
