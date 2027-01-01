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


PC = 10280


def solve(x):
    *D, T = x
    require(len(D) == 3 and all(len(v) > 0 for v in D) and 1 <= len(T) <= 2000)
    n = sum(map(len, D))
    require(n <= 19 and len(T) * 2**n <= 6000000)
    ops = []
    for L in D:
        v = [[[1, 0], [0, 1]]]
        for r in L:
            a, b = vec(r, 2)
            h = math.isqrt(a * a + b * b)
            require(h > 0 and h * h == a * a + b * b)
            v.append([[F(b, h), F(a, h)], [F(a, h), -F(b, h)]])
        ops.append(v)
    q = F(0)
    for term in T:
        c, *r = vec(term, 4)
        require(any(r) and all(0 <= i < len(v) for i, v in zip(r, ops)))
        q += F(c, 3) * sum(
            math.prod(ops[t][r[t]][int(i == t)][int(j == t)] for t in range(3))
            for i, j in product(range(3), repeat=2)
        )
    h = max(
        sum(c * a[i] * b[j] * d[k] for c, i, j, k in T)
        for a, b, d in product(*[[(1, *s) for s in product([-1, 1], repeat=len(L))] for L in D])
    )
    require(q > h)
    return dict(local=h, pure=str(q), visibility_upper=str(h / q))


if __name__ == "__main__":
    try:
        run()
    except Exception as exc:
        print("No certificate:", type(exc).__name__, file=sys.stderr)
        sys.exit(1)
