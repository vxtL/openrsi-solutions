"""Self-contained regression tests for the PC-91270 certificate checker."""

import runpy, unittest, json, itertools
from pathlib import Path
from fractions import Fraction as F

root = Path(__file__).resolve().parent

meas = runpy.run_path(str(root / "check.py"))

def base(pattern):
    def ket(p, q):
        return {"X": [1, (-1) ** q], "Y": [1, 1j * (-1) ** q], "Z": [1 - q, q]}[p]

    out = []
    for bits in itertools.product([0, 1], repeat=3):
        u, v, w = [ket(p, q) for p, q in zip(pattern, bits)]
        out.append(
            [[int((a * b * c).real), int((a * b * c).imag)] for a in u for b in v for c in w]
        )
    return out

class Test(unittest.TestCase):

    def test_measurements(self):
        all9 = [base("XYZ"[j] + "XYZ"[k] + "XYZ"[(j + k) % 3]) for j in range(3) for k in range(3)]
        self.assertEqual(meas["rank"](list(meas["targets"]())), 36)
        self.assertTrue(meas["evaluate"](all9, 9)["accepted"])
        self.assertFalse(meas["check"](all9[:6])["accepted"])
        repeated = meas["check"]([base("ZZZ")] * 6)
        self.assertEqual(repeated["missing"], 30)
        with self.assertRaises(ValueError):
            meas["check"](all9)

if __name__ == "__main__":
    unittest.main()
