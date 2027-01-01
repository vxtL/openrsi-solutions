"""Exact certificate replay. Only a matching local claim returns success."""

import json
import math
import sys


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


PC = 90221


def graph(n, E):
    require(type(n) is int and type(E) is list)
    for e in E:
        i, j = vec(e, 2)
        require(0 <= i < j < n)
    require(len(set(map(tuple, E))) == len(E))
    return [sum(1 << (i ^ a ^ b) for a, b in E if i in (a, b)) for i in range(n)]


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
    n, L = x
    require(1 <= n <= 9 and 1 <= len(L) <= 96)

    def pair(v):
        R = [a for a, b in v]
        I = [b for a, b in v]
        return [R + I, [-b for b in I] + R]

    B = []
    for f, w, p, E in L:
        require(type(f) is int and type(w) is int and 0 <= w <= f < 2**n and w & f == w)
        graph(n, E)
        vec(p, n)
        a = []
        for j in range(2**n):
            t = sum(k for i, k in enumerate(p) if j >> i & 1) + 2 * sum(
                (j >> u) & (j >> v) & 1 for u, v in E
            )
            a.append([(1, 0), (0, 1), (-1, 0), (0, -1)][t % 4] if j & f == w else (0, 0))
        B.extend(pair(a))
    r = rank(B)
    for i in range(n + 1):
        B.extend(pair([(int(wt(j) == i), 0) for j in range(1 << n)]))
    require(r == rank(B))
    return dict(upper=len(L), complex_span_dimension=r // 2, optimal_by_dimension=len(L) == n + 1)


if __name__ == "__main__":
    try:
        run()
    except Exception as exc:
        print("No certificate:", type(exc).__name__, file=sys.stderr)
        sys.exit(1)
