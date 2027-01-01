"""Exact certificate replay. Only a matching local claim returns success."""

import itertools
import json
import sys
from fractions import Fraction as F
from functools import lru_cache


def require(ok):
    if not ok:
        raise ValueError("invalid certificate or claim")


def pairs(xs):
    d = dict(xs)
    require(len(d) == len(xs))
    return d


def tree(x):
    if type(x) is list:
        for v in x:
            tree(v)
    else:
        require(type(x) is int and abs(x) <= 10**12)


def vec(x, n):
    require(type(x) is list and len(x) == n and all(type(i) is int for i in x))
    return x


def dot(x, y):
    require(len(x) == len(y))
    return sum(a * b for a, b in zip(x, y))


def wt(x):
    return bin(x).count("1")


def run():
    require(len(sys.argv) == 2)
    with open(sys.argv[1], "rb") as f:
        raw = f.read(1500001)
    require(len(raw) <= 1500000)
    d = json.loads(raw.decode("utf-8"), object_pairs_hook=pairs)
    require(type(d) is dict and set(d) == {"pc", "input", "claim"})
    require(type(d["pc"]) is int and d["pc"] == PC)
    tree(d["input"])
    out = solve(d["input"])
    canonical = lambda v: json.dumps(v, sort_keys=True, allow_nan=False, separators=(",", ":"))
    require(canonical(out) == canonical(d["claim"]))
    print(canonical({"pc": PC, "verified": out}))


PC = 15173


def graph(n, E):
    require(type(n) is int and type(E) is list)
    for e in E:
        i, j = vec(e, 2)
        require(0 <= i < j < n)
    require(len(set(map(tuple, E))) == len(E))
    return [sum(1 << (i ^ a ^ b) for a, b in E if i in (a, b)) for i in range(n)]


def solve(x):
    n, E = x
    require(1 <= n <= 32)
    A = graph(n, E)
    require(all(not A[i] & A[j] for i, j in E))

    @lru_cache(None)
    def poly(m):
        if not m:
            return [1]
        i = max((j for j in range(n) if m >> j & 1), key=lambda j: wt(A[j] & m))
        r = m ^ (1 << i)
        return [
            a + b for a, b in itertools.zip_longest(poly(r), [0] + poly(r & ~A[i]), fillvalue=0)
        ]

    c = poly((1 << n) - 1)
    a = len(c) - 1
    mean = F(dot(c, range(len(c))), sum(c))
    return dict(coefficients=c, alpha=a, mean=str(mean), delta_upper=str(a / mean - 1))


if __name__ == "__main__":
    try:
        run()
    except Exception as exc:
        print("No certificate:", type(exc).__name__, file=sys.stderr)
        sys.exit(1)
