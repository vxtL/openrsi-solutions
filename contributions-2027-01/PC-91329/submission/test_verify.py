import json
import subprocess
import sys
import unittest
from fractions import Fraction as Q
from pathlib import Path

import compare
import verify as v

HERE = Path(__file__).resolve().parent
EXAMPLE = (HERE / "example.json").read_bytes()


def small():
    item = json.loads(EXAMPLE)
    item["branches"] = item["branches"][:1]
    return item


def run(doc):
    return v.verify(json.dumps(doc).encode())


class CertificateTests(unittest.TestCase):
    def test_full_certificate(self):
        r = v.verify(EXAMPLE)
        self.assertEqual(r["branch_count"], 16)
        self.assertEqual(max(x["image_ratio_ppm_upper"] for x in r["bounds"]), 797421)
        self.assertEqual(max(x["lipschitz_ppm_upper"] for x in r["bounds"]), 824103)

    def test_degree_comparison(self):
        out = compare.compare(small()["axes"])
        self.assertEqual(out["zero_sums"], 90)
        self.assertEqual(out["distinct_squared_cosines"], 45)
        self.assertEqual(out["half_winding_counts"], {-1: 52, 0: 256, 1: 52})

    def test_row_and_site_permutations(self):
        doc = small()
        doc["axes"].reverse()
        for row in doc["axes"]:
            row.reverse()
        z = doc["branches"][0]["center"]
        z[:] = z[4:] + z[2:4] + z[:2]
        self.assertEqual(run(doc), run(small()))

    def test_all_axes_independently_shifted(self):
        doc = small()
        doc["axis_radius"] = "1/1000"
        for i, row in enumerate(doc["axes"]):
            for j, a in enumerate(row):
                for k in range(3):
                    a[k] = str(Q(a[k]) + Q((-1) ** (i + j + k), 1000))
        self.assertEqual(run(doc)["branch_count"], 1)

    def test_overwide_axes(self):
        doc = small()
        doc["axis_radius"] = "1/5"
        with self.assertRaisesRegex(v.Invalid, "self-map"):
            run(doc)

    def test_overwide_phase(self):
        doc = small()
        doc["phase_radius"] = 1
        with self.assertRaisesRegex(v.Invalid, "self-map"):
            run(doc)

    def test_contraction_is_separate(self):
        doc = small()
        doc["branches"][0]["radius"] = "1/80"
        with self.assertRaisesRegex(v.Invalid, "contraction"):
            run(doc)

    def test_failed_center(self):
        doc = small()
        doc["branches"][0]["center"][0] = 0
        with self.assertRaisesRegex(v.Invalid, "self-map"):
            run(doc)

    def test_singular(self):
        doc = small()
        doc["axes"][3] = doc["axes"][2]
        with self.assertRaisesRegex(v.Invalid, "singular"):
            run(doc)

    def test_duplicate_branch(self):
        doc = small()
        doc["branches"] *= 2
        with self.assertRaisesRegex(v.Invalid, "not separated"):
            run(doc)

    def test_antipodal_alias(self):
        a = [(Q(1), Q(0))] * 3
        b = [(Q(-1), Q(0))] * 3
        with self.assertRaisesRegex(v.Invalid, "antipodal"):
            v.distinct([(a, Q(1, 99)), (b, Q(1, 99))])

    def test_zero_axis_in_box(self):
        doc = small()
        doc["axes"][0][0] = [0, 0, doc["axis_radius"]]
        with self.assertRaisesRegex(v.Invalid, "zero vector"):
            run(doc)

    def test_bad_radius_or_scalar(self):
        for bad in (0, -1, True, None, "1/0", "1e-3", 0.12, 10**14, "1/1000000000000"):
            doc = small()
            doc["axis_radius"] = bad
            with self.assertRaises(v.Invalid):
                run(doc)

    def test_wrong_shape_and_extra_fields(self):
        doc = small()
        doc["axes"].pop()
        with self.assertRaises(v.Invalid):
            run(doc)
        doc = small()
        doc["branches"][0]["precomputed_inverse"] = []
        with self.assertRaises(v.Invalid):
            run(doc)

    def test_corrupt_bytes(self):
        for bad in (b'{"schema":1,"schema":2}', b'{"x": NaN}', b"[]" * 50000, b""):
            with self.assertRaises(v.Invalid):
                v.verify(bad)

    def test_upper_modulus(self):
        for z in ((Q(0), Q(0)), (Q(1, 10**90), Q(0)), (Q(5, 12), Q(8, 9))):
            self.assertGreaterEqual(v.upper(z) ** 2, v.norm2(z))

    def test_complex_matrix_element(self):
        # Compare the rational polynomial with direct spinor/Pauli multiplication.
        x, y, w = 2, -4, 3
        z = (Q(2, 5), Q(1, 4))
        val, _, _, _ = v.expansion((x, y, w), z, Q(0))
        t = complex(*z)
        expected = -t * (w + (x - 1j * y) * t) + (x + 1j * y - w * t)
        self.assertAlmostEqual(complex(*val), expected)

    def test_cli_and_optimized_mode(self):
        for name, code, verdict in (
            ("example.json", 0, "CERTIFIED_AMBIGUOUS_BOX"),
            ("verify.py", 1, "INCONCLUSIVE"),
        ):
            p = subprocess.run(
                [sys.executable, "-I", "-B", "-O", str(HERE / "verify.py"), str(HERE / name)],
                capture_output=True,
            )
            self.assertEqual(p.returncode, code)
            self.assertEqual(json.loads(p.stdout)["verdict"], verdict)


if __name__ == "__main__":
    unittest.main()
