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


PC = 6977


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
    angles, c = x
    require(len(angles) >= 3 and all(len(v) >= 2 for v in angles) and sum(map(len, angles)) <= 13)
    for v in angles:
        vec(v, len(v))
    points = list(product(*(range(len(v)) for v in angles)))
    vec(c, len(points))
    require(0 < len(c) <= 90 and any(c))
    best = -sum(map(abs, c)) - 1
    for strat in product(*(list(product([-1, 1], repeat=len(v))) for v in angles)):
        row = [math.prod(v[i] for v, i in zip(strat, P)) for P in points]
        s = dot(row, c)
        if s > best:
            best = s
            tight = []
        if s == best:
            tight.append(row + [1])
    ghz = dot(c, [[1, 0, -1, 0][sum(t) % 4] for t in product(*angles)])
    return dict(
        local=best,
        algebraic=sum(map(abs, c)),
        dimension=rank(tight) - 1,
        ambient=len(c),
        ghz=ghz,
        separated=ghz > best,
    )


if __name__ == "__main__":
    try:
        run()
    except Exception as exc:
        print("No certificate:", type(exc).__name__, file=sys.stderr)
        sys.exit(1)
