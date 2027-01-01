"""Exact certificate replay. Only a matching local claim returns success."""

import json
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


PC = 7724


def solve(x):
    D, n, r, h, V = x
    require(all(type(v) is int for v in [D, n, r, h]))
    require(
        3 <= D <= 32
        and 2 <= n <= 6
        and D**n <= 400
        and 0 < h < 2 * r
        and (3 * D - 2) * r <= 2 * (D - 1) * h
    )
    m = D**n
    for a in V:
        vec(a, m)
    a, b, c, d = V
    q = [a[i] * c[j] + b[i] * d[j] for i, j in product(range(m), repeat=2)]
    s = dot(q, q)
    require(s > 0)
    v = q
    for pos in range(n):
        k = D**pos
        w = [r * t for t in v]
        for i in range(m):
            if i // k % D:
                continue
            for j in range(m):
                if j // k % D:
                    continue
                J = [i * m + j + k * u * (m + 1) for u in range(D)]
                total = sum(v[l] for l in J)
                for l in J:
                    w[l] += (h - r) * (D - 1) * v[l] - r * total
        v = w
    t = dot(v, q)
    require(t < 0)
    return dict(integer_form=t, expectation=str(F(t, s * (h * D * (D - 1)) ** n)), distillable=True)


if __name__ == "__main__":
    try:
        run()
    except Exception as exc:
        print("No certificate:", type(exc).__name__, file=sys.stderr)
        sys.exit(1)
