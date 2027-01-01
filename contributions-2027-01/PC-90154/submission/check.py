"""Exact certificate replay. Only a matching local claim returns success."""

import json
import sys
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations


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


PC = 90154


def bracket(p, q, n):
    return (wt((p >> n) & q) + wt((q >> n) & p)) % 2


def solve(x):
    a, e, D, C, Y = x
    n = len(a).bit_length() - 1
    require(1 <= n <= 5 and len(a) == 2**n and type(D) is int and D > 0)
    vec(a, len(a))
    s = dot(a, a)
    r, t = vec(e, 2)
    require(s > 0 and 0 < r < t and 0 < len(C) <= 4000)
    V = set()
    for p in range(4**n):
        v = sum(b * a[i ^ (p % (2**n))] * (-1) ** (wt(i & (p >> n)) % 2) for i, b in enumerate(a))
        if abs(v) * t >= s * r:
            V.add(p)
    mass = Counter()
    for w, L in C:
        vec(L, len(L))
        require(type(w) is int and w >= 0 and len(set(L)) == len(L) and set(L) <= V)
        require(all(not bracket(p, q, n) for p, q in combinations(L, 2)))
        for p in L:
            mass[p] += w
    require(all(mass[p] >= D for p in V))
    W = {}
    for row in Y:
        v, w = vec(row, 2)
        require(v in V and w >= 0 and v not in W)
        W[v] = w
    require(len(W) <= 28)

    @lru_cache(None)
    def opt(T):
        if not T:
            return 0
        p = T[0]
        U = T[1:]
        return max(opt(U), W[p] + opt(tuple(v for v in U if not bracket(p, v, n))))

    require(opt(tuple(W)) <= D)
    return dict(
        vertices=len(V), lower=str(F(sum(W.values()), D)), upper=str(F(sum(w for w, _ in C), D))
    )


if __name__ == "__main__":
    try:
        run()
    except Exception as exc:
        print("No certificate:", type(exc).__name__, file=sys.stderr)
        sys.exit(1)
