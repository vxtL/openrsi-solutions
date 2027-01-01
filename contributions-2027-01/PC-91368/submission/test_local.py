"""Self-contained regression tests for the PC-91368 certificate checker."""

import runpy, unittest, json, itertools
from pathlib import Path
from fractions import Fraction as F

root = Path(__file__).resolve().parent

ks = runpy.run_path(str(root / "check.py"))

def e(n, i):
    return [[int(i == j), 0] for j in range(n)]

class Test(unittest.TestCase):

    def test_rays(self):
        ref = json.loads((root / "reference.json").read_text())
        result = ks["check"](ref)
        self.assertEqual(
            (result["accepted"], result["bases"], result["orthogonal_pairs"]), (True, 16, 151)
        )
        for i, v in enumerate(ref):
            if i % 2:
                ref[i] = [[-b, a] for a, b in v]
        self.assertTrue(ks["check"](ref)["accepted"])
        basis = [e(5, j) for j in range(5)]
        self.assertEqual(len(ks["check"](basis)["colour_one"]), 1)
        with self.assertRaises(ValueError):
            ks["check"](basis + [[[0, 2]] + [[0, 0]] * 4])

if __name__ == "__main__":
    unittest.main()
