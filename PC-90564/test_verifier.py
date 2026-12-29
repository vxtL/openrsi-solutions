"""Run with python3 -I -B test_verifier.py in a clean checkout."""
import importlib.util
import json
from pathlib import Path
import random
import subprocess
import sys
import unittest


HERE = Path(__file__).resolve().parent
EXAMPLES = HERE / "examples"


def load_local(module):
    spec = importlib.util.spec_from_file_location(module, HERE / (module + ".py"))
    result = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(result)
    return result


check = load_local("check")
oracle = load_local("fourier_oracle")


def sample(name):
    return json.loads((EXAMPLES / (name + ".json")).read_bytes())


def encode(obj):
    return json.dumps(obj, separators=(",", ":")).encode("ascii")


def powers(values):
    # A reduced quotient may contain over 1000 decimal digits. Test the
    # emitted strings even with Python's stricter 640-digit conversion cap.
    out = []
    for text in values:
        digits = text.removeprefix("-")
        if not digits.isascii() or not digits.isdigit():
            raise ValueError("Malformed decimal coefficient")
        value = 0
        for digit in digits:
            value = 10*value + int(digit)
        out.append(-value if text.startswith("-") else value)
    return tuple(out)


class ExactScores(unittest.TestCase):
    def cross_check(self, obj):
        """Check D, T, D^4, gap and normalized purity by the defining formula."""
        result = check.verify(encode(obj))
        d, second, fourth, histogram = oracle.evaluate(obj)
        d2 = oracle.multiply(d, d)
        d4 = oracle.multiply(d2, d2)
        reduce = oracle.reduce20
        self.assertEqual(sum(histogram.values()), 625)
        self.assertEqual(reduce(second), reduce([25*t for t in d2]))
        self.assertEqual(reduce(d), reduce(oracle.real_pair(*powers(result["D"]))))
        self.assertEqual(reduce(d4), reduce(oracle.real_pair(*powers(result["D4"]))))
        total = oracle.real_pair(*powers(result["T"]))
        self.assertEqual(reduce(fourth), reduce([25*t for t in total]))
        gap = oracle.real_pair(*powers(result["gap_numerator"]))
        self.assertEqual(reduce(gap), reduce([25*x-49*y for x, y in zip(fourth, d4)]))
        a, b, c = powers(result["purity"])
        self.assertGreater(c, 0)
        numerator = oracle.real_pair(a, b)
        self.assertEqual(reduce([c*t for t in fourth]),
                         reduce([25*t for t in oracle.multiply(numerator, d4)]))
        return result, histogram

    def test_basis_includes_identity(self):
        result, hist = self.cross_check(sample("basis"))
        self.assertEqual(result["purity"], ["1", "0", "1"])
        self.assertEqual(result["verdict"], "ABOVE")
        self.assertEqual(hist[(1,) + (0,)*7], 25)
        self.assertEqual(hist[(0,)*8], 600)

    def test_two_coordinates_no_carry(self):
        obj = sample("basis")
        # This subgroup of F_5^2 is not a subgroup of Z/25.
        obj["amplitudes"][:5] = [[1, 0]] * 5
        result, _ = self.cross_check(obj)
        self.assertEqual(result["purity"], ["1", "0", "1"])
        self.assertEqual(check.add_group(4, 1), 0)
        self.assertEqual(check.add_group(20, 5), 0)
        self.assertEqual(check.add_group(24, 6), 0)

    def test_dense_complex(self):
        result, _ = self.cross_check(sample("complex"))
        self.assertEqual(result["purity"], ["42905709", "0", "352275361"])

    def test_exact_cubic_and_identity_term(self):
        obj = sample("trace_cubic")
        roots = [[int(i == j) - int(j == 4) for i in range(4)] for j in range(5)]
        self.assertEqual(obj["amplitudes"],
                         [roots[(2*i**3 + 12*i*j*j) % 5] for i, j in oracle.G])
        result, hist = self.cross_check(obj)
        self.assertEqual(result["verdict"], "EQUALITY")
        self.assertFalse(result["counterexample"])
        self.assertEqual(result["gap_numerator"], ["0", "0"])
        self.assertEqual(result["purity"], ["49", "0", "625"])
        self.assertEqual(hist[(625,) + (0,)*7], 1)
        self.assertEqual(hist[(25,) + (0,)*7], 600)
        self.assertEqual(hist[(0,)*8], 24)
        # Dropping the identity would remove 1/25 and fake a strict violation.
        self.assertLess((30625 - 390625//25) * 625, 49*390625)

    def test_nonrational_real_subfield(self):
        result, _ = self.cross_check(sample("irrational"))
        self.assertEqual(result["purity"], ["14893471261", "-119487360", "177410282401"])
        self.assertEqual(result["verdict"], "ABOVE")

    def test_near_equality_is_above(self):
        obj = sample("trace_cubic")
        obj["amplitudes"] = [[n * 10**50 for n in row] for row in obj["amplitudes"]]
        obj["amplitudes"][0][0] += 1
        result, _ = self.cross_check(obj)
        p, q, r = powers(result["purity"])
        self.assertEqual(q, 0)
        self.assertTrue(0 < (625*p - 49*r)*10**95 < 625*r)
        self.assertEqual(result["verdict"], "ABOVE")

    def test_deterministic_random_vectors(self):
        rng = random.Random(90564)
        for ring, width in (("gaussian", 2), ("cyclotomic5", 4)):
            for bound in (1, 10**64 - 1):
                with self.subTest(ring=ring, bound=bound):
                    z = [[rng.randint(-bound, bound) for _ in range(width)]
                         for _ in range(25)]
                    self.cross_check({"schema": "pc90564/v1", "ring": ring, "amplitudes": z})

    def test_shift_conjugation_and_scale(self):
        obj = sample("complex")
        expected = check.verify(encode(obj))["purity"]
        z = obj["amplitudes"]
        # Shift by (2,3), conjugate, and multiply by 7+11i.
        transformed = []
        for i in range(5):
            for j in range(5):
                x, y = z[5*((i+2) % 5) + (j+3) % 5]
                transformed.append([7*x+11*y, 11*x-7*y])
        obj["amplitudes"] = transformed
        self.assertEqual(check.verify(encode(obj))["purity"], expected)

    def test_nonrational_scale_preserves_equality(self):
        obj = sample("trace_cubic")
        # Multiply every amplitude by 1+omega, reducing omega^4.
        obj["amplitudes"] = [[a-d, b+a-d, c+b-d, c] for a, b, c, d in obj["amplitudes"]]
        result, _ = self.cross_check(obj)
        self.assertEqual(result["D"], ["50", "25"])
        self.assertEqual(result["purity"], ["49", "0", "625"])
        self.assertEqual(result["verdict"], "EQUALITY")


class ArithmeticControls(unittest.TestCase):
    def test_sign_near_cancellation(self):
        self.assertEqual(check.sign((0, 0)), 0)
        self.assertEqual(check.sign((0, 1)), 1)
        self.assertEqual(check.sign((-1, 1)), -1)
        # (2+sqrt(5))^n = u+v*sqrt(5), u^2-5v^2=(-1)^n.
        u, v = 1, 0
        for n in range(1, 200):
            u, v = 2*u+5*v, u+2*v
            self.assertEqual(check.sign((u-v, -2*v)), (-1)**n)
            self.assertEqual(check.sign((v-u, 2*v)), -(-1)**n)

    def test_strict_branch_synthetic_totals_only(self):
        # These are test values, NOT a candidate state. The CLI recomputes both.
        for t, expected in [(30624, "STRICT_COUNTEREXAMPLE"),
                            (30625, "EQUALITY"), (30626, "ABOVE")]:
            result = check.report("gaussian", (25, 0), (t, 0))
            self.assertEqual(result["verdict"], expected)
            self.assertEqual(result["counterexample"], t == 30624)
            self.assertEqual(check.EXIT_CODES[expected] == 0, t == 30624)

    def test_invariants_fail_closed(self):
        for d, t in [(0, 0), (-1, 1), (1, 0), (1, 2)]:
            with self.assertRaises(ArithmeticError):
                check.report("gaussian", (d, 0), (t, 0))
        with self.assertRaises(ArithmeticError):
            check.real_part("cyclotomic5", (1, 1, 0, 0))
        with self.assertRaises(ArithmeticError):
            check.real_part("gaussian", (0, 1))

    def test_large_decimal_output(self):
        self.assertEqual(check.decimal_text(-10**1202 - 77), "-1" + "0"*1200 + "77")


class Rejections(unittest.TestCase):
    def test_forged_claims_and_unknown_keys(self):
        obj = sample("basis")
        for key in ("T", "D", "counterexample", "threshold", "purity", "verdict", "__class__"):
            with self.subTest(key=key), self.assertRaises(check.Invalid):
                check.verify(encode(dict(obj, **{key: 0})))

    def test_invalid_shape_or_type(self):
        obj = sample("basis")
        z = obj["amplitudes"]
        bad = [None, [], 1, {}, dict(obj, schema=5), dict(obj, ring=[])]
        bad += [dict(obj, amplitudes=v) for v in (None, z[:-1], z + [z[0]], [[0, 0]]*25)]
        for item in ([1], [1, 2, 3], ["1", 0], [True, 0], [1, None], [[], 0], "1", 1, {}):
            bad.append(dict(obj, amplitudes=[item] + z[1:]))
        for item in bad:
            with self.subTest(item=item), self.assertRaises(check.Invalid):
                check.verify(encode(item))

    def test_json_traps(self):
        data = encode(sample("basis"))
        for token in (b"NaN", b"Infinity", b"-Infinity", b"1.0", b"1e0", b"01"):
            with self.subTest(token=token), self.assertRaises(check.Invalid):
                check.verify(data.replace(b"[1,0]", b"[" + token + b",0]"))
        for bad in (b"", b"\xff", data + data, data + b"\x00", b"["*3000 + b"]"*3000,
                    b'{"\\u0072ing":"gaussian",' + data[1:],
                    b'{"schema":"pc90564/v1",' + data[1:]):
            with self.assertRaises(check.Invalid):
                check.verify(bad)

    def test_limits(self):
        obj = sample("basis")
        for key in ("schema", "ring"):
            with self.assertRaises(check.Unsupported):
                check.verify(encode(dict(obj, **{key: "other"})))
        raw = encode(obj)
        check.parse(raw.ljust(check.MAX_BYTES))
        with self.assertRaises(check.Unsupported):
            check.verify(raw.ljust(check.MAX_BYTES + 1))
        obj["amplitudes"][0][0] = 1-10**64
        self.assertEqual(check.verify(encode(obj))["purity"], ["1", "0", "1"])
        obj["amplitudes"][0][0] -= 1
        with self.assertRaises(check.Unsupported):
            check.verify(encode(obj))

    def test_cli(self):
        for args, code, verdict in [
                ([], 2, "INVALID"), (["missing.json"], 2, "INVALID"),
                (["basis.json", "basis.json"], 2, "INVALID"),
                (["basis.json"], 1, "ABOVE"), (["trace_cubic.json"], 1, "EQUALITY"),
                (["invalid_zero.json"], 2, "INVALID"), (["invalid_forged.json"], 2, "INVALID"),
                (["unsupported.json"], 3, "OUT_OF_SCOPE")]:
            with self.subTest(args=args):
                run = subprocess.run([sys.executable, "-I", "-B", str(HERE / "check.py"),
                                      *[str(EXAMPLES / x) for x in args]],
                                     capture_output=True, text=True, timeout=20)
                self.assertEqual(run.returncode, code, run.stderr)
                self.assertEqual(run.stderr, "")
                self.assertEqual(len(run.stdout.splitlines()), 1)
                reply = json.loads(run.stdout)
                self.assertEqual(reply["problem"], "PC-90564")
                self.assertEqual(reply["verdict"], verdict)
                if code >= 2:
                    self.assertNotIn("purity", reply)
                    self.assertNotIn("counterexample", reply)
                else:
                    self.assertIn("purity", reply)
                    self.assertFalse(reply["counterexample"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
