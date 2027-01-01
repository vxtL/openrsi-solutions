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


PC = 1410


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
    d = len(a)
    vec(a, d)
    require(3 <= d <= 24 and min(a) >= 0 and max(a) > 0)
    bases(B, d, 4)
    cost = F(0)
    for i, j in product(range(2), repeat=2):
        for r, u in enumerate(B[i]):
            for t, v in enumerate(B[2 + j]):
                w = (r - t if i == j else t - r - i) % d
                cost += F(
                    w * dot(a, [l * m for l, m in zip(u, v)]) ** 2,
                    dot(a, a) * dot(u, u) * dot(v, v),
                )
    return dict(lower=str(4 - 2 * cost / (d - 1)))


if __name__ == "__main__":
    try:
        run()
    except Exception as exc:
        print("No certificate:", type(exc).__name__, file=sys.stderr)
        sys.exit(1)
