"""Independent series checks and negative controls for PC-91314."""
import json
from math import comb
from pathlib import Path
import unittest
from verify import certify, basis, ctx, R
from patterns import check


class Checks(unittest.TestCase):
    def setUp(self):
        self.v = json.loads(Path(__file__).with_name("trials.json").read_text())

    def test_basis(self):
        ctx.prec = 512
        for j in range(13):
            # Coefficient of z^(2j) by the direct binomial expansion.
            for t in (R(0), R(1)/4, R(5)/8, R(1)):
                value = R(0)
                for m in range(j, 2*j+1):
                    frac = R((-1)**m * (2*m+1) * comb(2*m,m) * comb(m,2*j-m))/(4**m)
                    value += frac * (4*t*(1-t))**(m-j) * t**(2*j-m)
                self.assertTrue(basis(j)(t).contains(value))
                self.assertTrue((basis(j)(t)-value).rad() < R('1e-90'))

    def test_helmholtz(self):
        self.assertTrue(certify(1,self.v[0]).contains(R(1)/2))

    def test_reject(self):
        a = self.v[4]
        for i,v in ((1,a[0]), (3,'0'), (4,'nan'), (1,'0.4'), (0,0.2),
                    (2,'1'), (5,'0.1234'), (1, '0.'+'2'*1300)):
            b = a.copy()
            b[i] = v
            with self.subTest(change=(i,v)), self.assertRaises(ValueError):
                certify(5,b)
        with self.assertRaises(ValueError):
            certify(5,a[:-1])
        with self.assertRaises(ValueError):
            certify(True,self.v[0])

    def test_beyond_48(self):
        a = self.v[48]
        L = certify(49,a)
        self.assertTrue(R('2.5283424588334') < L < R('2.5283424588336'))
        b = a.copy()
        b[0] = b[0][:188]
        with self.assertRaises(ValueError):
            certify(49,b)

    def test_interlacing(self):
        self.assertEqual(check(), 8255)


if __name__ == '__main__':
    unittest.main()
