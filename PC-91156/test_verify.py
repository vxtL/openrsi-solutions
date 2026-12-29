"""Adversarial controls for the offline verifier."""
import json
from pathlib import Path
import random
import unittest
from unittest.mock import patch
import subprocess
import tempfile
import sys
from fractions import Fraction as F
import verify as v


class Controls(unittest.TestCase):
    def setUp(self):
        self.data = v.load(Path(__file__).with_name('family3.json'))

    def test_family_certificates(self):
        for n in range(2,10):
            data = v.load(Path(__file__).with_name('family%d.json' % n))
            ans = v.verify(data, complete=n<=3)
            self.assertEqual((ans['minima'],ans['saddles']), (2*n-2,3*n-3))
            self.assertEqual(ans['generic_lower_bound'],5*n-5)
            self.assertFalse(ans['counterexample'])
            if n<=3:
                self.assertEqual(ans['exact_count'],5*n-5)

    def test_threshold_only(self):
        # Simulated classifier outputs for testing the strict decision only.
        # They do not describe roots of the fixture.
        for kind, boundary in [('minimum', 4), ('saddle', 6)]:
            for extra in (0, 1):
                data = dict(self.data, boxes=self.data['boxes'][:boundary+extra])
                with patch.object(v, 'isolate', return_value=kind):
                    ans = v.verify(data)
                self.assertEqual(ans['generic_lower_bound'], 10 + 2*extra)
                self.assertEqual(ans['counterexample'], bool(extra))

    def test_balanced_omission(self):
        data = v.load(Path(__file__).with_name('family2.json'))
        kinds = v.verify(data)['types']
        omit = {kinds.index('minimum'), kinds.index('saddle')}
        data['boxes'] = [b for i,b in enumerate(data['boxes']) if i not in omit]
        ans = v.verify(data)
        self.assertEqual(ans['minima']-ans['saddles'], -1)
        with self.assertRaisesRegex(v.Inconclusive, 'unresolved coverage'):
            v.verify(data, complete=True)

    def test_cli_verdict(self):
        base = [sys.executable, '-B', str(Path(v.__file__).resolve())]
        def run(*args):
            return subprocess.run(base+list(args), cwd=Path(v.__file__).parent,
                                  capture_output=True, text=True, check=False)
        valid = run('--complete', '--', 'family3.json')
        self.assertEqual(valid.returncode, 1)
        self.assertIs(json.loads(valid.stdout)['counterexample'], False)
        self.assertEqual(run('--', '--help').returncode, 2)
        self.assertNotIn('true', run('--help').stdout)

    def test_size_cap(self):
        with tempfile.TemporaryDirectory() as folder:
            p = Path(folder) / 'large.json'
            p.write_bytes(b'{}'+b' '*1_999_998)
            self.assertEqual(v.load(p), {})
            with p.open('ab') as handle:
                handle.write(b' ')
            with self.assertRaisesRegex(v.Inconclusive, 'file too long'):
                v.load(p)

    def test_sparse(self):
        a = v.verify(v.load(Path(__file__).with_name('sparse.json')),True)
        self.assertEqual((a['minima'],a['saddles'],a['exact_count']), (1,3,4))

    def test_saddles_alone(self):
        kinds = v.verify(self.data)['types']
        self.data['boxes'] = [r for r,k in zip(self.data['boxes'],kinds) if k=='saddle']
        ans = v.verify(self.data)
        self.assertEqual((ans['minima'],ans['saddles'],ans['generic_lower_bound']),(0,6,10))
        self.assertNotIn('exact_count',ans)
        with self.assertRaises(v.Inconclusive):
            v.verify(self.data,True)

    def test_duplicate_and_touching_boxes(self):
        self.data['boxes'].append(self.data['boxes'][0])
        with self.assertRaisesRegex(v.Inconclusive, 'overlapping'):
            v.verify(self.data)
        self.data['boxes'] = [['3','0','1','1'],['5','0','1','1']]
        with self.assertRaisesRegex(v.Inconclusive, 'overlapping'):
            v.verify(self.data)

    def test_center_and_coincidence(self):
        self.data['boxes'][0][:2] = ['1','0']
        with self.assertRaisesRegex(v.Inconclusive, 'center'):
            v.verify(self.data)
        self.data['sites'][0] = self.data['sites'][1]
        with self.assertRaisesRegex(v.Inconclusive, 'coincide'):
            v.verify(self.data)

    def test_nonpositive_mass(self):
        self.data['sites'][0][-1] = self.data['error']
        with self.assertRaisesRegex(v.Inconclusive, 'mass'):
            v.verify(self.data)

    def test_spurious_root(self):
        self.data['boxes'][0][:2] = ['99','1']
        with self.assertRaisesRegex(v.Inconclusive, 'contraction'):
            v.verify(self.data)

    def test_degenerate_root(self):
        # At the origin H = diag(3,0) for unit distances and equal half masses.
        data = dict(error="0",sites=[["1","0","1/2"],["-1","0","1/2"]],
                    boxes=[["0","0","1/1000","1/1000"]])
        with self.assertRaisesRegex(v.Inconclusive,'signature'):
            v.verify(data)

    def test_budget(self):
        with self.assertRaisesRegex(v.Inconclusive,'budget'):
            v.verify(self.data,True,1)

    def test_strict_json(self):
        for bad in (1.0, False, '1e700','NaN','1/0','-1'):
            self.data['error'] = bad
            with self.assertRaises(v.Inconclusive):
                v.verify(self.data)
        with self.assertRaises(v.Inconclusive):
            json.loads('{"sites":[],"sites":[]}',object_pairs_hook=v.unique)

    def test_outward_arithmetic_against_fractions(self):
        rng = random.Random(91156)
        for _ in range(100):
            a = F(rng.randrange(-200,201),37)
            b = F(rng.randrange(1,300),73)
            x,y = (v.floor(a),v.ceil(a)),(v.floor(b),v.ceil(b))
            for (l,h),z in [(v.mul(x,y),a*b),(v.div(x,y),a/b),
                            (v.square(x),a*a),(v.sub(x,y),a-b),(v.add(x,y),a+b)]:
                self.assertLessEqual(l,z*v.S)
                self.assertGreaterEqual(h,z*v.S)
            l,h = v.sqrt(y)
            self.assertLessEqual(l*l,b*v.S*v.S)
            self.assertGreaterEqual(h*h,b*v.S*v.S)


if __name__=='__main__':
    unittest.main()
