import json, unittest, random, tempfile
from pathlib import Path
from fractions import Fraction
from itertools import product
from check import check, compare, score_of, sign_at_spike

HERE = Path(__file__).resolve().parent


def oracle(v):
    # Tensor-product action by independent 2x2 blocks, exact at these small test amplitudes.
    a = [complex(*z) for z in v]
    val = 0
    for pattern in product("IXYZ", repeat=4):
        z = a[:]
        for k, p in enumerate(pattern):
            for j in range(16):
                if j & (1 << k):
                    continue
                l = j + (1 << k)
                u, w = z[j], z[l]
                z[j], z[l] = {"I": (u, w), "X": (w, u), "Y": (-1j * w, 1j * u), "Z": (u, -w)}[p]
        r = sum(t.conjugate() * s for t, s in zip(a, z))
        if r.imag:
            raise ArithmeticError()
        val += int(r.real) ** 4
    return Fraction(val, int(sum((x.conjugate() * x).real for x in a)) ** 4)


class Tests(unittest.TestCase):
    def test_pauli(self):
        r = random.Random(91526)
        for _ in range(7):
            v = [[r.randrange(-3, 4), r.randrange(-3, 4)] for _ in range(16)]
            self.assertEqual(score_of(v), oracle(v))
            self.assertEqual(score_of(v), score_of([[-9 * y, 9 * x] for x, y in v]))

    def test_norm(self):
        self.assertEqual(sign_at_spike([3, 2, 4, 8]), 0)
        self.assertEqual(sign_at_spike([0, 1, 0]), -1)
        self.assertEqual(sign_at_spike([1, 1, 0]), 1)
        self.assertEqual(compare(Fraction(1)), -1)
        self.assertEqual(compare(Fraction(16)), 1)

    def test_valid(self):
        self.assertEqual(score_of([[1, 0]] + [[0, 0]] * 15), 16)
        self.assertEqual(check(HERE / "near.json")["verdict"], "ABOVE")

    def test_invalid(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "test.json"
            for data in [
                "{}",
                '{"amplitudes":[],"amplitudes":[]}',
                '{"amplitudes":[[true,1]]}',
                '{"amplitudes":[[1.2,3]]}',
                json.dumps({"amplitudes": [[0, 0]] * 16}),
                '{"amplitudes":[[' + "9" * 129 + ",0]]}",
                " " * 66000,
            ]:
                p.write_text(data)
                with self.assertRaises(ValueError):
                    check(p)


if __name__ == "__main__":
    unittest.main()
