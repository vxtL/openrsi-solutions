import itertools
import json
import subprocess
import sys
import unittest
from fractions import Fraction as Q
from pathlib import Path

import candidates
import replay
import verify as v

HERE = Path(__file__).resolve().parent


def dense_solve(A, b):
    n = len(A)
    rows = [row + [rhs] for row, rhs in zip(A, b)]
    for i in range(n):
        j = next(j for j in range(i, n) if rows[j][i])
        rows[i], rows[j] = rows[j], rows[i]
        rows[i] = [x / rows[i][i] for x in rows[i]]
        for j in range(n):
            if i != j:
                f = rows[j][i]
                rows[j] = [x - f * y for x, y in zip(rows[j], rows[i])]
    return [row[-1] for row in rows]


class Check(unittest.TestCase):
    def test_sparse_inverse_against_dense(self):
        # Corners of the forcing intervals. Repeated neighbors at p=1,2 are added.
        a, b, S = Q(7, 5), Q(3, 10), 10**30
        for p in (1, 2, 3, 5, 7):
            c = [Q(x, 29) for x in (7, -9, 3, 12, 1, -13, -1)[:p]]
            c = [Q(int(x * S), S) for x in c]
            r = [Q(i + 1, 1000) for i in range(p)]
            A = [[Q(0)] * p for _ in range(p)]
            for i in range(p):
                A[i][i] += 2 * a * c[i]
                A[i][i - 1] -= b
                A[i][(i + 1) % p] += 1
            blocks, _ = v.make_blocks([int(x * S) for x in c], [int(x * S) for x in r], S, a, b)
            root = v.tree(blocks, 0, p, S)
            rot = list(v.rotations(root, None, S))
            self.assertEqual(len(rot), p)
            for bits in itertools.product((0, 1), repeat=p):
                rhs = [
                    1 + b * c[i - 1] - a * c[i] ** 2 - c[(i + 1) % p] - a * r[i] ** 2 * bits[i]
                    for i in range(p)
                ]
                sol = dense_solve(A, rhs)
                for i, block in enumerate(rot):
                    for j in (0, 1):
                        low, high = v.minus(block.v[j], block.z[j])
                        det = v.minus(v.plus((S, S), root.block.det), v.trace(root.block.M))
                        self.assertTrue(det[0] * det[1] > 0)
                        bounds = [Q(x, y) for x in (low, high) for y in det]
                        self.assertLessEqual(min(bounds), sol[i - j])
                        self.assertGreaterEqual(max(bounds), sol[i - j])

    def test_fixed_parameter_saddle(self):
        out = replay.run("saddle")
        self.assertFalse(out["diagnostic"]["strict_jury"])
        self.assertIn("Jury", out["official_refusal"])

    def test_near18(self):
        out = replay.run("near18")
        self.assertEqual(out["diagnostic"]["trace_ppm"], [384755, 384756])
        self.assertIn("inclusion", out["official_refusal"])

    def test_near115(self):
        out = replay.run("near115")
        self.assertEqual(out["diagnostic"]["trace_ppm"], [-663256, -663255])
        self.assertGreater(out["diagnostic"]["base_shift22_entry_abs_lower"], 10**25)
        self.assertIn("inclusion", out["official_refusal"])

    def test_repetition(self):
        self.assertEqual(replay.run("near115", 2)["diagnostic"]["period"], 230)

    def test_regenerate_inputs(self):
        for name, args in candidates.SEEDS.items():
            self.assertEqual(
                candidates.make(*args), json.loads((HERE / (name + ".json")).read_bytes())
            )

    def test_trace_invariant_under_rotation(self):
        c, r, S = v.parse((HERE / "near115.json").read_bytes())
        a, b, _ = replay.CASES["near115"]
        for k in (0, 1, 22, 95):
            out = v.analyze(c[k:] + c[:k], r[k:] + r[:k], S, a, b)
            self.assertEqual(out["trace_ppm"], [-663256, -663255])

    def test_displaced_center(self):
        c, r, S = v.parse((HERE / "near115.json").read_bytes())
        c[45] += S // 10**44
        a, b, _ = replay.CASES["near115"]
        with self.assertRaisesRegex(v.Inconclusive, "inclusion"):
            v.analyze(c, r, S, a, b)

    def test_jury_is_strict(self):
        for s in (1, -1):
            self.assertEqual(v.jury_gap((s * 7, s * 7), (-3, -3), 10), 0)
            self.assertEqual(v.jury_gap((s * 6, s * 6), (-3, -3), 10), 1)
            self.assertEqual(v.jury_gap((s * 8, s * 8), (-3, -3), 10), -1)
            with self.assertRaises(v.Inconclusive):
                v.jury_gap((0, 0), (s * 10, s * 10), 10)

    def test_singular_linearization(self):
        # Slope 0.7 and determinant -0.3 imply eigenvalue one.
        with self.assertRaisesRegex(v.Inconclusive, "singular"):
            v.analyze([-250], [1], 1000, Q(7, 5), Q(3, 10))

    def test_noncontained_box(self):
        self.assertTrue(v.contained([0], [100], 1000, Q(3, 10)))
        self.assertFalse(v.contained([0], [1200], 1000, Q(3, 10)))
        with self.assertRaisesRegex(v.Inconclusive, "contained"):
            v.analyze([-1700], [2], 1000, Q(7, 5), Q(3, 10))

    def test_signed_rounding(self):
        for i, j, k, l in itertools.product(range(-3, 4), repeat=4):
            if i <= j and k <= l:
                x, y = v.times((i, j), (k, l), 7)
                exact = [Q(a * b, 7) for a in (i, j) for b in (k, l)]
                self.assertLessEqual(x, min(exact))
                self.assertGreaterEqual(y, max(exact))
                self.assertLess(min(exact) - x, 1)
                self.assertLess(y - max(exact), 1)

    def test_unknown_fields_refused(self):
        data = json.loads((HERE / "near18.json").read_bytes())
        for field in ("a", "b", "mode", "period", "trace", "vertices"):
            with self.assertRaises(v.Inconclusive):
                v.verify(json.dumps(dict(data, **{field: 1})).encode())

    def test_malformed_centers(self):
        data = json.loads((HERE / "saddle.json").read_bytes())
        for x in ("-0", "1.2", "01", "+3", "1e-6", "9" * 2000, 0, True, Q):
            data["centers"] = [None if x is Q else x]
            with self.assertRaises(v.Inconclusive):
                v.verify(json.dumps(data).encode())

    def test_invalid_schema(self):
        good = json.loads((HERE / "saddle.json").read_bytes())
        for k, x in (
            ("places", False),
            ("places", 2000),
            ("radii", ["0"]),
            ("radii", ["-3"]),
            ("centers", []),
            ("schema", "other"),
        ):
            with self.assertRaises(v.Inconclusive):
                v.verify(json.dumps(dict(good, **{k: x})).encode())
        for raw in (b'{"a":1,"a":2}', b'{"a":NaN}', b"12.34", b"[]", b"x" * (v.MAX_BYTES + 1)):
            with self.assertRaises(v.Inconclusive):
                v.verify(raw)

    def test_cli_rejects_all_fixtures(self):
        for name in replay.CASES:
            p = subprocess.run(
                [
                    sys.executable,
                    "-O",
                    "-B",
                    "-I",
                    str(HERE / "verify.py"),
                    str(HERE / (name + ".json")),
                ],
                capture_output=True,
            )
            self.assertEqual(p.returncode, 1)
            self.assertEqual(json.loads(p.stdout)["verdict"], "INCONCLUSIVE")


if __name__ == "__main__":
    unittest.main()
