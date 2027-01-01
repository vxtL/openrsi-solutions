"""Exact certificate replay. Only a matching local claim returns success."""

import json
import sys
from fractions import Fraction as F
from itertools import combinations, product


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


PC = 1409


def bases(B, d, m):
    require(len(B) == m)
    for b in B:
        require(len(b) == d)
        for v in b:
            vec(v, d)
            require(dot(v, v) > 0)
        require(all(dot(v, w) == 0 for v, w in combinations(b, 2)))


def solve(x):
    a, *B = x
    vec(a, 27)
    bases(B, 3, 6)
    norm = dot(a, a)
    require(norm > 0)
    score = F(0)
    for i, j, k, r, t in [
        (0, 0, 0, 0, 1),
        (0, 1, 1, 1, 1),
        (1, 0, 1, 1, 1),
        (1, 1, 0, 1, 1),
        (1, 1, 1, 0, 2),
        (1, 0, 0, 2, -1),
        (0, 1, 0, 2, -1),
        (0, 0, 1, 2, -1),
    ]:
        for u, v in product(range(3), repeat=2):
            l, m, n = B[i][u], B[2 + j][v], B[4 + k][(r - u - v) % 3]
            amplitude = dot(a, [s * t * h for s, t, h in product(l, m, n)])
            score += F(t * amplitude**2, norm * dot(l, l) * dot(m, m) * dot(n, n))
    require(score > 3)
    return dict(value=str(score))


if __name__ == "__main__":
    try:
        run()
    except Exception as exc:
        print("No certificate:", type(exc).__name__, file=sys.stderr)
        sys.exit(1)
