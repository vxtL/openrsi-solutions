"""Small exact tests, including a stationary solve independent of Chain.jump."""
from contextlib import redirect_stdout
from fractions import Fraction as F
from io import BytesIO, StringIO
from math import comb
from pathlib import Path
import unittest

from audit import certify, read_vectors, LARGE, SCALE
from rigor import Chain, apply, low, high, enclose, margins


def solve(matrix, column):
    a = [[F(x) for x in row] + [F(b)] for row, b in zip(matrix, column)]
    for k in range(len(a)):
        p = next(i for i in range(k, len(a)) if a[i][k])
        a[p], a[k] = a[k], a[p]
        a[k] = [x/a[k][k] for x in a[k]]
        for i, row in enumerate(a):
            if i != k and row[k]:
                a[i] = [x-row[k]*y for x, y in zip(row, a[k])]
    return [row[-1] for row in a]


def generator(c, d, r):
    states = [format(x, "0%db" % (2*c.n))[::-1] for x in c.states]
    matrix = [[F(0)]*c.N for _ in states]
    for i, x in enumerate(states):
        for j, char in enumerate(x):
            k = (j+1) % len(x)
            if char + x[k] == "10":
                y = list(x)
                y[j], y[k] = "0", "1"
                rate = r if j in (0, d) else 1
                matrix[i][states.index("".join(y))] += rate
                matrix[i][i] -= rate
    return matrix


def mean(pi, f):
    return sum(x*y for x, y in zip(pi, f))


def poisson(q, y):
    n = len(q)
    return solve(q[:-1]+[[1]*n], [v-sum(y)/n for v in y[:-1]]+[0])


def bernstein(t, array):
    m = len(array)-1
    return sum(comb(m, j)*t**j*(1-t)**(m-j)*x for j, x in enumerate(array))


class ExactTests(unittest.TestCase):
    def test_against_direct_equations(self):
        for n in (2, 3):
            c = Chain(n)
            unit = generator(c, 1, F(1))
            u = poisson(unit, [-row[i] for i, row in enumerate(unit)])
            scale = 10**13
            for d in range(1, n+1):
                _, slow = c.split(d)
                v = poisson(unit, apply(slow, u))
                actual = apply(slow, v)
                lo, den, _ = low(c, d)
                obs = high(c, d, [round(scale*x) for x in u],
                           [round(scale*x) for x in v], scale)
                f, factor, err = obs
                self.assertLessEqual(max(abs(x-F(y, factor)) for x, y in zip(actual, f)), err)
                ctrl = [[(i+3*j)**2 % 17 for i in range(c.N)] for j in range(5)]
                intervals = enclose(c, d, obs, F(1, 2), F(1), ctrl, 100)
                for r in (F(1, 20), F(1, 3), F(1, 2), F(3, 4), F(15, 16), F(1)):
                    q = generator(c, d, r)
                    pi = solve(list(zip(*q))[:-1] + [[1]*c.N], [0]*(c.N-1)+[1])
                    current = r*sum(w for w, x in zip(pi, c.states) if x & 3 == 1)
                    self.assertEqual(mean(pi, lo)/den, 2*current/r)
                    predicted = (F(n*n, 2*n-1)+
                                 (1-r)*sum(apply(slow, u))/c.N+
                                 (1-r)**2*mean(pi, actual))
                    self.assertEqual(predicted, (2*n-2+2/r)*current)
                    if r >= F(1, 2):
                        lower, upper = zip(*intervals)
                        self.assertLessEqual(bernstein(2*r-1, lower), mean(pi, actual))
                        self.assertGreaterEqual(bernstein(2*r-1, upper), mean(pi, actual))

    def test_reflected_neighbor(self):
        self.assertEqual(margins([[(1, 3)], [(5, 8)], [(11, 13)]]), [-6, 6])


class StreamTests(unittest.TestCase):
    def setUp(self):
        with Path(__file__).with_name("example_n2.jsonl").open("rb") as src:
            self.rows = list(read_vectors(src, 6))

    def audit(self, rows):
        with redirect_stdout(StringIO()):
            return certify(Chain(2), 4, 9, rows)

    def test_small_certificate(self):
        self.assertEqual([row[0]*10**8//1 for row in self.audit(self.rows)],
                         [22857142, 6349206, 28828828, 22222222])

    def test_shift_invariance(self):
        self.assertEqual(self.audit(self.rows),
                         self.audit([[x+10**25 for x in row] for row in self.rows]))

    def test_missing_and_extra(self):
        for bad in (self.rows[:-1], self.rows+[[0]*6], [[]]+self.rows[1:]):
            with self.assertRaises(ValueError):
                self.audit(bad)

    def test_corrupted_vectors(self):
        for i, delta in ((0, LARGE), (2, LARGE), (3, 10*SCALE), (-1, 10*SCALE)):
            rows = [v.copy() for v in self.rows]
            rows[i][0] += delta
            with self.assertRaises(ValueError):
                self.audit(rows)

    def test_rejects_nonintegers(self):
        for bad in (True, None, 1.0, "1"):
            self.rows[2][0] = bad
            with self.assertRaises(ValueError):
                self.audit(self.rows)

    def test_bad_encoding(self):
        for s in (b"[]", b"false\n", b"[" + b"1"*600 + b"]\n"):
            with self.assertRaises(ValueError):
                list(read_vectors(BytesIO(s), 6))


if __name__ == "__main__":
    unittest.main()
