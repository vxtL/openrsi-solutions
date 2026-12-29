"""Exact, one-sided PC-90148 witness checker. Python 3.9+, standard library."""
import json
import math
import sys
from fractions import Fraction

MAX_BYTES = 2_000_000
MAX_DEGREE = 12
MAX_DIGITS = 30
ZERO, ONE = (), (1,)


class Invalid(ValueError):
    """Outside the certificate format. No mathematical verdict."""


class Failure(Exception):
    """A precise test on the represented candidate failed."""


def require(condition, why):
    if not condition:
        raise Invalid(why)


def vec(data, n, name):
    require(type(data) is list and len(data) == n, f"{name}: expected {n} entries")
    return data


def integer(x):
    require(type(x) is int and abs(x) < 10**MAX_DIGITS, "integer coefficient required or too large")
    return x


def rational(v):
    a, b = map(integer, vec(v, 2, "rational endpoint"))
    require(b > 0, "endpoint denominator must be positive")
    return Fraction(a, b)


# Low degree first, trailing zeros removed, () for zero.
def trim(x):
    while x and x[-1] == 0:
        x.pop()
    return tuple(x)


def plus(x, y, sign=1):
    a = list(x) + [0] * max(0, len(y) - len(x))
    for j, v in enumerate(y):
        a[j] += sign * v
    return trim(a)


def times(n, x):
    return tuple(n*c for c in x) if n else ZERO


def primitive(x):
    if not x:
        return x
    c = math.gcd(*x)
    return tuple(v // c for v in x)


def gcd_poly(a, b):
    """Q[X] gcd up to a nonzero scalar via primitive pseudo-remainders."""
    a, b = primitive(a), primitive(b)
    while b:
        while len(a) >= len(b):
            shifted = (0,) * (len(a) - len(b)) + b
            a = primitive(plus(times(b[-1], a), times(-a[-1], shifted)))
        a, b = b, a
    return a


def eval_at(p, t):
    y = 0
    for c in reversed(p):
        y = y*t + c
    return y


class RealRoot:
    """Reduce products modulo a monic polynomial, test identities at one root."""
    def __init__(self, polynomial, interval):
        require(type(polynomial) is list and 2 <= len(polynomial) <= MAX_DEGREE+1,
                "monic polynomial of degree 1..12 required")
        p = tuple(map(integer, polynomial))
        require(p[-1] == 1, "polynomial must be monic")
        a, b = map(rational, vec(interval, 2, "interval"))
        require(a < b and eval_at(p, a)*eval_at(p, b) < 0, "root must be strictly bracketed")
        # Rational interval Horner evaluation of p' on [a,b].
        lo = hi = 0
        for j in range(len(p)-1, 0, -1):
            ends = (lo*a, lo*b, hi*a, hi*b)
            lo, hi = min(ends)+j*p[j], max(ends)+j*p[j]
        require(lo > 0 or hi < 0, "derivative sign uncertified; narrow the interval")
        self.p, self.a, self.b = p, a, b
        self.d = len(p)-1

    def from_json(self, x):
        if type(x) is int:
            return times(integer(x), ONE)
        require(type(x) is list and 1 <= len(x) <= self.d, "invalid polynomial coefficient array")
        return trim(list(map(integer, x)))

    def amplitude(self, z):
        if type(z) is int:
            return self.from_json(z), ZERO
        x, y = vec(z, 2, "amplitude")
        return self.from_json(x), self.from_json(y)

    def vanishes(self, r):
        if not r:
            return True
        if len(r) == 1:
            return False
        # Irreducibility is unnecessary. A common root is simple and unique
        # in the certified interval, so the gcd changes sign precisely then.
        g = gcd_poly(self.p, r)
        return eval_at(g, self.a)*eval_at(g, self.b) < 0

    def mul(self, x, y):
        if not x or not y:
            return ZERO
        if len(x) == 1:
            return times(x[0], y)
        if len(y) == 1:
            return times(y[0], x)
        c = [0] * (len(x) + len(y) - 1)
        for j, a in enumerate(x):
            for k, b in enumerate(y):
                c[j+k] += a*b
        while len(c) > self.d:
            m = c.pop()
            if m:
                for j in range(self.d):
                    c[len(c)-self.d+j] -= m*self.p[j]
        return trim(c)

    def cmul(self, z, w):
        a, b = z
        c, d = w
        return plus(self.mul(a, c), self.mul(b, d), -1), plus(self.mul(a, d), self.mul(b, c))

    def abs2(self, z):
        a, b = z
        return plus(self.mul(a, a), self.mul(b, b))

    def dot(self, v, w):
        # conjugate-linear in v
        out = ZERO, ZERO
        for (a, b), y in zip(v, w):
            out = cadd(out, self.cmul((a, times(-1, b)), y))
        return out

    def invariants(self, v):
        rows = [v[j:j+3] for j in (0, 3, 6)]
        q, det = ZERO, (ZERO, ZERO)
        for j in range(3):
            for k in range(j, 3):
                q = plus(q, times(1 if j == k else 2, self.abs2(self.dot(rows[j], rows[k]))))
            k, l = (j+1) % 3, (j+2) % 3
            minor = cadd(self.cmul(rows[1][k], rows[2][l]), self.cmul(rows[1][l], rows[2][k]), -1)
            det = cadd(det, self.cmul(rows[0][j], minor))
        return q, self.abs2(det)


def cadd(z, w, sign=1):
    return plus(z[0], w[0], sign), plus(z[1], w[1], sign)


def spectrum_check(field, data):
    """Triples (norm squared, unnormalised purity, squared determinant)."""
    base_det, base_cube = None, None
    pbad, dbad = [], []
    for i, (n, q, det) in enumerate(data):
        n2 = field.mul(n, n)
        n3 = field.mul(n2, n)
        if not field.vanishes(plus(times(5, q), times(-3, n2))):
            pbad.append(i)
        if i == 0:
            base_det, base_cube = det, n3
        elif not field.vanishes(plus(field.mul(base_cube, det), field.mul(base_det, n3), -1)):
            dbad.append(i)
    return pbad, dbad


def verify(doc):
    require(type(doc) is dict and set(doc) == {"format", "polynomial", "interval", "bases"},
            "expected exactly format, polynomial, interval, bases")
    require(doc["format"] == "pc90148-v1", "unsupported format")
    f = RealRoot(doc["polynomial"], doc["interval"])
    vs = [tuple(map(f.amplitude, vec(v, 9, "column")))
          for b in vec(doc["bases"], 10, "bases")
          for v in vec(b, 9, "basis")]
    norms = [f.dot(v, v)[0] for v in vs]
    for i, n in enumerate(norms):
        require(not f.vanishes(n), f"zero column {i}")
    within = cross = 0
    for i, v in enumerate(vs):
        for j in range((i//9)*9, i):
            if not all(f.vanishes(t) for t in f.dot(v, vs[j])):
                raise Failure(f"not orthogonal: columns {j}, {i}")
            within += 1
    for i, v in enumerate(vs):
        for j in range((i//9)*9):
            a = f.abs2(f.dot(v, vs[j]))
            if not f.vanishes(plus(times(9, a), f.mul(norms[i], norms[j]), -1)):
                raise Failure(f"not unbiased: columns {j}, {i}")
            cross += 1
    data = [(n, *f.invariants(v)) for n, v in zip(norms, vs)]
    pbad, dbad = spectrum_check(f, data)
    count = f"within={within} cross={cross} spectra={len(data)}"
    if (within, cross, len(data)) != (360, 3645, 90):
        raise RuntimeError("incomplete audit")
    if pbad or dbad:
        raise Failure(f"{count} purity!=3/5: {len(pbad)} first={pbad[:1]} "
                      f"det!=det[0]: {len(dbad)} first={dbad[:1]}")
    return count + " purity=3/5 common determinant certified"


def unique_object(items):
    out = dict(items)
    require(len(out) == len(items), "duplicate JSON key")
    return out


def reject_number(_):
    raise Invalid("only decimal integers allowed")


def parse_int(s):
    require(len(s.lstrip("-")) <= MAX_DIGITS, "oversized integer")
    return int(s)


def parse(raw):
    require(len(raw) <= MAX_BYTES, "input too large")
    return json.loads(raw.decode("utf-8"), object_pairs_hook=unique_object,
                      parse_int=parse_int, parse_constant=reject_number, parse_float=reject_number)


def main(argv):
    try:
        require(len(argv) == 2, "usage: python3 -I -B verify.py certificate.json")
        with open(argv[1], "rb") as handle:
            doc = parse(handle.read(MAX_BYTES+1))
        result = verify(doc)
    except Failure as err:
        print("REJECT", err)
        return 1
    except (ValueError, OSError, RecursionError) as err:
        print("INVALID_OR_UNSUPPORTED", err)
        return 2
    print("ACCEPT", result)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
