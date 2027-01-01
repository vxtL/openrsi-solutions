"""Self-contained regression tests for the PC-91387 certificate checker."""

import runpy, unittest, json, itertools
from pathlib import Path
from fractions import Fraction as F

root = Path(__file__).resolve().parent

def script(k):
    return runpy.run_path(str(root / "check.py"))

def clone(a):
    return json.loads(json.dumps(a))

def identical():
    groups = [[[[1, 0]]] for _ in range(4)]
    return dict(
        states=groups,
        k=2,
        roots=[dict(Y=[[[1, 0]] * 4 for _ in groups], denominator=2)]
        + [dict(Y=[[[707106781187, 0]] * 2 for _ in range(2)], denominator=10**12)] * 6,
    )

class Test(unittest.TestCase):

    def test_pgm(self):
        lib = script(91387)
        a = identical()
        out = lib["check"](a)
        self.assertEqual(out["full_lower"], "3")
        self.assertFalse(out["accepted"])
        self.assertTrue(6 <= lib["F"](out["list_upper"]) < lib["F"](601, 100))
        b = clone(a)
        b["roots"][0]["Y"][1][1] = [-1, 0]
        with self.assertRaises(ValueError):
            lib["check"](b)
        b = clone(a)
        b["roots"][0]["Y"][1][1] = [20, 0]
        self.assertFalse(lib["check"](b)["accepted"])

    def test_mixed(self):
        lib = script(91387)
        rows = [[(1, 0), (0, 0)], [(0, 0), (1, 0)], [(0, 0), (0, 0)]]
        y = [[[int(i == j and i < 2), 0] for j in range(3)] for i in range(3)]
        self.assertEqual(lib["enclosure"](rows, [0, 0, 1], dict(Y=y, denominator=1)), (0, 0))
        v = [[(2, 0)], [(0, 2)], [(2, 0)], [(0, -2)]]
        y = [[list(lib["inner"](x, z)) for z in v] for x in v]
        self.assertEqual(lib["enclosure"](v, [0, 0, 1, 1], dict(Y=y, denominator=4)), (8, 8))

if __name__ == "__main__":
    unittest.main()
