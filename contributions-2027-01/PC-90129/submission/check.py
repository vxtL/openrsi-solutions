"""Exact certificate replay. Only a matching local claim returns success."""

import json
import sys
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


PC = 90129


def mul(z, w):
    a, b = z
    c, d = w
    return a * c - b * d, a * d + b * c


def plus(z, w):
    return z[0] + w[0], z[1] + w[1]


def norm(z):
    return z[0] ** 2 + z[1] ** 2


def solve(x):
    M, p, z = x
    require(len(M) == len(z) == 8 and sorted(vec(p, 8)) == list(range(8)))
    for v in M:
        require(len(v) == 8)
        for a in v:
            vec(a, 2)
    for a in z:
        vec(a, 2)
    require(len(set(map(norm, z))) == 1 and norm(z[0]) > 0)
    r = sum(map(norm, M[0]))
    require(r > 0 and all(sum(map(norm, v)) == r for v in M))
    for v, w in combinations(M, 2):
        t = (0, 0)
        for a, (b, c) in zip(v, w):
            t = plus(t, mul(a, (b, -c)))
        require(t == (0, 0))
    W = [[mul(z[j], b) for b in M[p[j]]] for j in range(8)]
    s = t = (0, 0)
    for j in range(8):
        s = plus(s, W[j][j])
    for i, j, k in product(range(8), repeat=3):
        t = plus(t, mul(mul(W[i][j], W[j][k]), W[k][i]))
    require(s == t == (0, 0))
    return dict(antipodal=True)


if __name__ == "__main__":
    try:
        run()
    except Exception as exc:
        print("No certificate:", type(exc).__name__, file=sys.stderr)
        sys.exit(1)
