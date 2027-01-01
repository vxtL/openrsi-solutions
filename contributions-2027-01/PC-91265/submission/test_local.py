"""Self-contained regression tests for the PC-91265 certificate checker."""

import runpy, unittest, json, itertools
from pathlib import Path
from fractions import Fraction as F

root = Path(__file__).resolve().parent

cnot = runpy.run_path(str(root / "check.py"))

def protocol(L):
    H = [[[1, 0], [1, 0]], [[1, 0], [-1, 0]]]
    X = [[[0, 0], [1, 0]], [[1, 0], [0, 0]]]

    def adjacent(a, b):
        s = 6 - a - b
        return (
            [["local", b, H]]
            + [["drift", L // 4], ["local", s, X]] * 2
            + [["phase", a, -L // 2], ["phase", b, -L // 2], ["local", b, H]]
        )

    return dict(L=L, pulses=(adjacent(1, 2) + adjacent(2, 3)) * 2)

class Test(unittest.TestCase):

    def test_protocol(self):
        for L in (8, 16, 32, 64, 128):
            p = protocol(L)
            self.assertEqual(
                cnot["check"](p),
                dict(accepted=False, exact_gate=True, faster=False, JT=[2 * L, L]),
            )
        p = protocol(16)
        p["pulses"][1] = ["drift", 3]
        self.assertFalse(cnot["check"](p)["exact_gate"])
        p["pulses"][0] = ["local", 1, [[[1, 0], [1, 0]], [[2, 0], [0, -1]]]]
        with self.assertRaises(ValueError):
            cnot["check"](p)
        for t, flag in [(156, True), (157, False)]:
            out = cnot["check"](dict(L=128, pulses=[["drift", t]]))
            self.assertEqual(out["faster"], flag)
            self.assertFalse(out["accepted"])

    def test_ring(self):
        for r in range(-60, 60):
            v = list(range(8))
            self.assertEqual(cnot["shift"](cnot["shift"](v, r, 8), -r, 8), v)
            self.assertEqual(cnot["shift"](v, r + 8, 8), [-x for x in cnot["shift"](v, r, 8)])

if __name__ == "__main__":
    unittest.main()
