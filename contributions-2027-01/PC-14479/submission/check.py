"""Exact certificate replay. Only a matching local claim returns success."""

import json
import math
import sys
from collections import Counter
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


PC = 14479


def solve(x):
    m, L = x
    require(type(m) is int and 2 <= m <= 200 and 1 <= len(L) <= 8)
    for w, *v in L:
        require(type(w) is int and w > 0 and len(v) == 4)
        for r in v:
            vec(r, len(r))
            require(1 <= len(r) <= 24 and dot(r, r) > 0)
    s = sum(v[0] for v in L)
    n = len(L)

    @lru_cache(None)
    def H(S):
        M = [
            [math.prod(dot(v[k + 1], u[k + 1]) for k in range(4) if S >> k & 1) for u in L]
            for v in L
        ]
        B = [[F(L[i][0] * t, s * M[i][i]) for t in M[i]] for i in range(n)]
        d = math.lcm(*(q.denominator for r in B for q in r))
        P = [[int(q * d) for q in r] for r in B]
        C = list(zip(*[[int(i == j) * d - P[i][j] for j in range(n)] for i in range(n)]))
        ans = F(0)
        for j in range(1, m + 1):
            P = [[dot(row, col) for col in C] for row in P]
            ans += F(sum(P[i][i] for i in range(n)), j * d ** (j + 1))
        return ans

    coeff = Counter()
    for a, b, c, w in [
        (1, 2, 4, 2),
        (1, 4, 2, 1),
        (2, 4, 1, 1),
        (1, 2, 8, 1),
        (4, 8, 0, 1),
        (1, 2, 0, -1),
    ]:
        coeff[a | c] += w
        coeff[b | c] += w
        coeff[c] -= w
        coeff[a | b | c] -= w
    coeff.pop(0, None)
    z = sum(w * H(i) for i, w in coeff.items() if w)
    err = F(n, m + 1)
    lo = z + err * sum(min(w, 0) for w in coeff.values())
    hi = z + err * sum(max(w, 0) for w in coeff.values())
    a, b = math.floor(lo * 10**6), math.ceil(hi * 10**6)
    return dict(millionths=[a, b], negative_certified=b < 0)


if __name__ == "__main__":
    try:
        run()
    except Exception as exc:
        print("No certificate:", type(exc).__name__, file=sys.stderr)
        sys.exit(1)
