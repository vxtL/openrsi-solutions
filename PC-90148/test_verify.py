"""Tests include independent Eisenstein-integer arithmetic and true-purity decoys."""
import json
import subprocess
import sys
import tempfile
import unittest
from itertools import combinations, permutations
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import example
import verify as vc


def eisenstein(code):
    # Coordinates of a+b*w, w^2+w+1=0. No real-root arithmetic here.
    if type(code) is int:
        return code, 0
    if code == [-1, [0, 1]]:
        return 0, 2
    if code == [-1, [0, -1]]:
        return -2, -2
    raise ValueError("unexpected fixture symbol")


def eprod(*factors):
    a, b = 1, 0
    for c, d in factors:
        a, b = a*c-b*d, a*d+b*c-b*d
    return a, b


def esum(values):
    a, b = zip(*values)
    return sum(a), sum(b)


def sq(z):
    a,b = z
    return a*a-a*b+b*b


def overlap(v, w):
    return sq(esum(eprod((a-b, -b), t) for (a,b), t in zip(v, w)))


def stats(f, v):
    v = list(map(f.amplitude, v))
    return f.dot(v, v)[0], *f.invariants(v)


def diag(a, b, c):
    return [a, 0, 0, 0, b, 0, 0, 0, c]


class Benchmark(unittest.TestCase):
    def test_independent_oracle(self):
        doc = json.loads(Path(__file__).with_name("nine_equal.json").read_text())
        self.assertEqual(doc, example.specimen())
        vs = [[eisenstein(z) for z in v] for b in doc["bases"] for v in b]
        self.assertEqual(len(vs), 90)
        for i, v in enumerate(vs):
            n = 36 if i < 81 else 1
            self.assertEqual(overlap(v,v), n*n)
            for j in range(i):
                self.assertEqual(9*overlap(v, vs[j]),
                                 0 if i//9 == j//9 else n*(36 if j < 81 else 1))
            # e_2 is the sum of norms squared of all 2x2 minors by Cauchy-Binet.
            pairs = list(combinations(range(3), 2))
            e2 = sum(sq(esum([eprod(v[3*r+a], v[3*s+b]),
                              eprod((-1, 0), v[3*r+b], v[3*s+a])]))
                     for r,s in pairs for a,b in pairs)
            self.assertEqual(9*e2, 2*n*n if i < 81 else 0)
            terms = []
            for p in permutations(range(3)):
                sign = (-1)**sum(p[j] < p[k] for k,j in pairs)
                terms.append(eprod((sign, 0), *(v[3*k+p[k]] for k in range(3))))
            self.assertEqual(esum(terms), (0,0))

    def test_algebraic_perturbation(self):
        # Change one entry by (2-sqrt(3))**52. The offset is strictly
        # positive and smaller than 2e-30, so a tolerance test can miss it.
        a, b = 1, 0
        for _ in range(52):
            a, b = 2*a-3*b, 2*b-a
        d = example.specimen()
        self.assertEqual(d['bases'][0][0][0], 2)
        d['bases'][0][0][0] = [[2+a, b], 0]
        with self.assertRaisesRegex(vc.Failure, "not orthogonal: columns 0, 1"):
            vc.verify(d)

    def test_cubic_complete(self):
        with self.assertRaisesRegex(vc.Failure, r"within=360 cross=3645 spectra=90 purity!=3/5: 90.*det!=det\[0\]: 0"):
            vc.verify(example.specimen())

    def test_uncoupled_complete(self):
        with self.assertRaisesRegex(vc.Failure, r"cross=3645 spectra=90.*det!=det\[0\]: 54"):
            vc.verify(example.specimen(False))

    def test_reducible_with_rescaling(self):
        d = example.specimen()
        d.update(polynomial=[-6,-3,2,1], interval=[[3,2],[2,1]])
        # Replace ray 0 by 3i times itself.
        d["bases"][0][0] = [[0,3*v] if type(v) is int
                             else [[0,-3*v[1][1]],3*v[0]] for v in d["bases"][0][0]]
        with self.assertRaisesRegex(vc.Failure, "cross=3645 spectra=90"):
            vc.verify(d)

    def test_exact_root_choice(self):
        f = vc.RealRoot([-6,-3,2,1], [[3,2],[2,1]])
        self.assertTrue(f.vanishes((-3,0,1)))
        self.assertFalse(f.vanishes((2,1)))
        g = vc.RealRoot([-6,-3,2,1], [[-201,100],[-199,100]])
        self.assertTrue(g.vanishes((2,1)))
        self.assertFalse(g.vanishes((-3,0,1)))
        with self.assertRaises(vc.Invalid):
            vc.RealRoot([-6,-3,2,1], [[-3,1],[3,1]])

    def test_equal_target_purity_distinct_determinants(self):
        # t=sqrt(3+sqrt(10))+sqrt(5). A/B=sqrt(5) at t.
        f = vc.RealRoot([36,0,-608,0,244,0,-32,0,1], [[471,100],[473,100]])
        a = (-6,0,24,0,1)
        b = (0,8,0,4)
        c = lambda x: [list(x),0]
        rank2 = stats(f,diag(c(vc.plus(a,b)),c(vc.times(2,b)),0))
        rank3 = stats(f,diag(c(vc.plus((0,)+b,a,-1)),c(b),c(b)))
        self.assertTrue(f.vanishes(rank2[2]))
        self.assertFalse(f.vanishes(rank3[2]))
        self.assertEqual(vc.spectrum_check(f,[rank2,rank3]),([], [1]))
        for v in (rank2,rank3):
            self.assertEqual(vc.spectrum_check(f,[v]*90),([],[]))

    def test_well_formed_bad(self):
        d = example.specimen()
        d["bases"][0][0] = d["bases"][0][1]
        with self.assertRaisesRegex(vc.Failure, "orthogonal"):
            vc.verify(d)
        d = example.specimen()
        d["bases"][0] = d["bases"][1]
        with self.assertRaisesRegex(vc.Failure, "unbiased"):
            vc.verify(d)

    def test_zero_in_projection(self):
        d = example.specimen()
        d.update(polynomial=[-6,-3,2,1], interval=[[3,2],[2,1]])
        d["bases"][0][0] = [[[-3,0,1],0]]*9
        with self.assertRaisesRegex(vc.Invalid, "zero column"):
            vc.verify(d)

    def test_bad_schema(self):
        d = example.specimen()
        for bad in (dict(d,score=1),dict(d,format='custom'),dict(d,bases=d['bases'][:9]),
                    dict(d,polynomial=[-4,0,1]),dict(d,polynomial=[-3,0,2]),
                    dict(d,interval=[[-1,0],[4,1]])):
            with self.assertRaises(vc.Invalid):
                vc.verify(bad)
        for coeff in [1.0,True,1j,'1',[[0,0,3],0],[[],0],10**30]:
            d["bases"][2][4][3] = coeff
            with self.assertRaises(vc.Invalid):
                vc.verify(d)

    def test_cli(self):
        d = Path(__file__).resolve().parent
        for data, expected in [(b'{"a": 0, "a": 0}',2),(b'1e9',2),(b'NaN',2),
                               (b'9'*31,2),(b'[[]',2),(b' '*2_000_001,2),
                               (d.joinpath('nine_equal.json').read_bytes(),1)]:
            with tempfile.TemporaryDirectory() as td:
                path=Path(td,'case')
                path.write_bytes(data)
                p=subprocess.run([sys.executable,'-I','-B','-O',str(d/'verify.py'),str(path)],
                                 capture_output=True,text=True)
                self.assertEqual(p.returncode,expected,p.stderr)
                self.assertIn('REJECT' if expected==1 else 'INVALID_OR_UNSUPPORTED',p.stdout)


if __name__ == '__main__':
    unittest.main(verbosity=2)
