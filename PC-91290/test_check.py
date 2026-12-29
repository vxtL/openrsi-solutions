"""Exact algebra checks for the independent parts of the PC-91290 proof."""
from fractions import Fraction as Q
from itertools import product
import unittest
import check


class CrossBlock(unittest.TestCase):
    def test_identity(self):
        for l, m, p in product([Q(0), Q(1, 20), Q(1, 9)], [Q(1, 4), Q(1, 3), Q(2, 5)], [Q(1, 2), Q(101, 200)]):
            u, k = (1-l*l)/(1+l*l), 2*l/(1+l*l)
            q, h = (1+m*m)/(1-m*m), 2*m/(1-m*m)
            r, lam = p*q, (k+u*h)/(1+q*u)
            xi, eta = Q(1, 5), Q(1, 3)
            delta = 1-r
            D = q*eta-p*xi
            ze = q*delta*(1+k*h/q)/((q-p)*u)
            actual = (1+lam*lam)*(D/u-delta)+r*(xi-eta)*(1-lam*lam)-2*lam*k*D/u
            self.assertEqual(actual, (1-lam*lam)*(q-p)*(q*eta-ze))
            # Real and imaginary parts of alpha and conjugate beta are independent.
            for a, b in [(1, 0), (0, 1), (-2, 3)]:
                x = -2*l*(q*b+l*p*a)/(1-l*l)
                zbar = -2*l*(p*a+l*q*b)/(1-l*l)
                tbar, y = 2*q*b-zbar, 2*p*a-x
                self.assertEqual(x+l*tbar, 0)
                self.assertEqual(zbar+l*y, 0)
                first = x+(r-p)*a+lam*(tbar+(r-q)*b)
                second = zbar+(r-q)*b+lam*(y+(r-p)*a)
                self.assertEqual(first, a*(r-(1-lam*k)*p/u)+q*b*(lam*p+(lam-k)/u))
                self.assertEqual(second, a*(lam*r+(lam-k)*p/u)+q*b*(p-(1-lam*k)/u))

    def test_envelope(self):
        for x, y, z in product(range(1, 20), range(10), range(10)):
            d = x-y-z
            if d <= 0:
                continue
            v = x*x+y*y+z*z
            self.assertLessEqual((3*x-d)**2, 6*v-2*d*d)
            self.assertLessEqual((d+2*y)*(d+2*z), x*x)
            if y == z:
                self.assertEqual((3*x-d)**2, 6*v-2*d*d)

    def test_strict_boundaries(self):
        self.assertIsNone(check.possible((check.G, check.S, check.S//2, check.S, 0, check.S), check.S//2))
        # This point survives the old scalar tests with the threshold reduced to 1/3.
        old = check.G
        try:
            check.G = check.S//3
            point = (730000000,)*2+(641000000,)*2+(140000000,)*2
            self.assertIsNone(check.possible(point, check.S//2))
        finally:
            check.G = old

if __name__ == '__main__':
    unittest.main()
