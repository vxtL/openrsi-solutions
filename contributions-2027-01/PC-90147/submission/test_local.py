"""Self-contained regression tests for the PC-90147 certificate checker."""

import runpy, unittest, json, itertools
from pathlib import Path
from fractions import Fraction as F

root = Path(__file__).resolve().parent

code = runpy.run_path(str(root / "check.py"))

def e(n, i):
    return [[int(i == j), 0] for j in range(n)]

def steane():
    # Binary simplex [7,3,4], all nonzero vectors weight four.
    support = {
        (85 if k & 1 else 0) ^ (102 if k & 2 else 0) ^ (120 if k & 4 else 0) for k in range(8)
    }
    return [[[int((j ^ mask) in support), 0] for j in range(128)] for mask in (0, 127)]

class Test(unittest.TestCase):

    def test_steane(self):
        v = steane()
        self.assertEqual(code["evaluate"](v, 2)["operators"], 210)
        with self.assertRaises(ValueError):
            code["check"](v)
        self.assertFalse(code["check"](v + [e(128, 1)])["accepted"])
        with self.assertRaises(ValueError):
            code["check"](v + [v[0]])

if __name__ == "__main__":
    unittest.main()
