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


PC = 10277


def solve(x):
    v, A, B, C = x
    a, b, h = vec(v, 3)
    require(h > 0 and h + b >= 0 and h - b >= 2 * abs(a))

    def units(D):
        require(1 <= len(D) <= 100 and type(D) is list)
        for v in D:
            vec(v, 3)
            m = math.isqrt(dot(v, v))
            require(m > 0 and m * m == dot(v, v))
            yield [F(i, m) for i in v]

    A, B = list(units(A)), list(units(B))
    require(len(C) == len(A) and min(len(A), len(B)) <= 15)
    for row in C:
        vec(row, len(B))
    q = sum(
        c * dot([a * r[0], a * r[1], b * r[2]], s) / h
        for r, row in zip(A, C)
        for s, c in zip(B, row)
    )
    if len(A) > len(B):
        C = list(zip(*C))
    cols = list(zip(*C))
    local = max(sum(abs(dot(u, col)) for col in cols) for u in product([-1, 1], repeat=len(C)))
    require(q > local)
    return dict(value=str(q), local=local, CHSH_possible=max(2 * a * a, a * a + b * b) > h * h)


if __name__ == "__main__":
    try:
        run()
    except Exception as exc:
        print("No certificate:", type(exc).__name__, file=sys.stderr)
        sys.exit(1)
