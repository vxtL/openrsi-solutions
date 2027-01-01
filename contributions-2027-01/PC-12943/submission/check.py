"""Exact certificate replay. Only a matching local claim returns success."""

import json
import sys
from fractions import Fraction as F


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


PC = 12943


def solve(G):
    n = len(G)
    require(1 <= n <= 90)
    s = G[0][0]
    require(s > 0)
    for i, r in enumerate(G):
        vec(r, n)
        require(r[i] == s and all(v == G[j][i] and 2 * v <= s for j, v in enumerate(r) if j != i))
    T = G
    k = 0
    while any(any(r) for r in T):
        require(k < 6 and all(t[i] >= 0 for i, t in enumerate(T)))
        a = next(i for i, t in enumerate(T) if t[i] > 0)
        R = [i for i in range(len(T)) if i != a]
        T = [[T[i][j] - F(T[i][a] * T[a][j], T[a][a]) for j in R] for i in R]
        k += 1
    return dict(contacts=n, rank=k, exceeds_72=n > 72)


if __name__ == "__main__":
    try:
        run()
    except Exception as exc:
        print("No certificate:", type(exc).__name__, file=sys.stderr)
        sys.exit(1)
