"""Exact certificate replay. Only a matching local claim returns success."""

import json
import math
import sys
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


PC = 7276


def rank(rows):
    piv = {}
    for a in rows:
        for k, b in piv.items():
            if a[k]:
                a = [b[k] * u - a[k] * v for u, v in zip(a, b)]
                g = math.gcd(*a)
                if g:
                    a = [u // g for u in a]
        if any(a):
            piv[next(i for i, t in enumerate(a) if t)] = a
    return len(piv)


def solve(x):
    c, others = x
    require(type(others) is list and len(others) <= 3000)

    def inv(x):
        vec(x, 34)
        g = math.gcd(*x)
        require(g > 0)
        a = [abs(t) // g for t in x]
        return [
            sorted((a[i], sorted(a[10 + 6 * i : 16 + 6 * i])) for i in range(4)),
            sorted((a[4 + i], sorted(a[10 + i :: 6])) for i in range(6)),
        ]

    sig = inv(c)
    require(all(inv(v) != sig for v in others))
    rows = [list(y) + [a * b for a in y[:4] for b in y[4:]] for y in product([-1, 1], repeat=10)]
    h = max(dot(c, v) for v in rows)
    t = [v + [1] for v in rows if dot(c, v) == h]
    require(rank(t) == 34)
    return dict(support=h, tight=len(t), affine_dimension=33, excluded=len(others))


if __name__ == "__main__":
    try:
        run()
    except Exception as exc:
        print("No certificate:", type(exc).__name__, file=sys.stderr)
        sys.exit(1)
