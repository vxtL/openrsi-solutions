"""Exact certificate replay. Only a matching local claim returns success."""

import json
import math
import sys
from fractions import Fraction as F
from itertools import product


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


PC = 10279


def solve(x):
    A, B, C, T = x

    def plane(L):
        require(1 <= len(L) <= 128)
        for v in L:
            a, b = vec(v, 2)
            n = math.isqrt(a * a + b * b)
            require(n > 0 and n * n == a * a + b * b)
            yield F(a, n), F(b, n)

    A, B, C = map(lambda x: list(plane(x)), (A, B, C))
    require(
        len(T) == len(A)
        and len(A) + len(B) <= 19
        and len(C) * len(A) * len(B) * (1 << (len(A) + len(B) - 1)) <= 20000000
    )
    q = F(0)
    for (a, b), t in zip(A, T):
        require(len(t) == len(B))
        for (c, d), r in zip(B, t):
            vec(r, len(C))
            q += sum(w * ((a * c - b * d) * e - (a * d + b * c) * f) for w, (e, f) in zip(r, C))
    h = 0
    for s in product([-1, 1], repeat=len(A) - 1):
        D = [[dot([1, *s], v) for v in zip(*t)] for t in zip(*T)]
        h = max(
            h, max(sum(abs(dot(w, v)) for v in zip(*D)) for w in product([-1, 1], repeat=len(B)))
        )
    require(q > h)
    return dict(local=h, pure=str(q), visibility_upper=str(h / q))


if __name__ == "__main__":
    try:
        run()
    except Exception as exc:
        print("No certificate:", type(exc).__name__, file=sys.stderr)
        sys.exit(1)
