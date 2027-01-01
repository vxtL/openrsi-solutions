"""Exact certificate replay. Only a matching local claim returns success."""

import json
import math
import sys
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, permutations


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


PC = 90255


def solve(x):
    n, E = x
    require(1 <= n <= 8 and 2 * n <= len(E) <= 32 and len(E) % n == 0)
    d = 2 * len(E) // n
    A = Counter()
    for edge in E:
        i, j = vec(edge, 2)
        require(0 <= i <= j < n)
        A[i, j] += 1
    require(all(sum(e.count(i) for e in E) == d for i in range(n)))
    c = Counter({(0,) * n: 1})
    for e in E:
        t = Counter()
        for p, m in c.items():
            for i in e:
                if p[i] < d // 2:
                    t[p[:i] + (p[i] + 1,) + p[i + 1 :]] += m
        c = t
    count = c[(d // 2,) * n]
    a = [
        sum(v for (i, j), v in A.items() if i == j),
        sum(v * (v - 1) // 2 for (i, j), v in A.items() if i != j),
    ]
    for j in range(3, n + 1):
        total = 0
        for V in combinations(range(n), j):
            for b in permutations(V[1:]):
                if b[0] > b[-1]:
                    continue
                z = (V[0],) + b
                total += math.prod(A[tuple(sorted((z[i - 1], z[i])))] for i in range(j))
        a.append(total)
    a = a[:n]
    L = sum(F(t, (d - 1) ** (j + 1)) for j, t in enumerate(a))
    r = F(count * 2 ** len(E), math.comb(d, d // 2) ** n)
    require(r >= 1 and L > 0)
    return dict(
        orientations=count,
        cycles=a,
        L=str(L),
        ratio=str(r),
        constant_lower=str(2 * (r - 1) / (r + 1) / L),
    )


if __name__ == "__main__":
    try:
        run()
    except Exception as exc:
        print("No certificate:", type(exc).__name__, file=sys.stderr)
        sys.exit(1)
