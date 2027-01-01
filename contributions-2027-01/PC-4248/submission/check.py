"""Exact certificate replay. Only a matching local claim returns success."""

import json
import math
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


PC = 4248


def mul(z, w):
    a, b = z
    c, d = w
    return a * c - b * d, a * d + b * c


def plus(z, w):
    return z[0] + w[0], z[1] + w[1]


def norm(z):
    return z[0] ** 2 + z[1] ** 2


def graph(n, E):
    require(type(n) is int and type(E) is list)
    for e in E:
        i, j = vec(e, 2)
        require(0 <= i < j < n)
    require(len(set(map(tuple, E))) == len(E))
    return [sum(1 << (i ^ a ^ b) for a, b in E if i in (a, b)) for i in range(n)]


def solve(x):
    n, G, H, L = x
    require(2 <= n <= 11 and 1 <= len(L) <= 10)
    for r in L:
        a, b, c, d = vec(r, 4)
        require((a or b) and (c or d) and max(map(abs, r)) <= 50)

    def moments(E):
        graph(n, E)
        A = [(1, 0)] * (1 << n)
        for a, b, c, d in L:
            h = math.isqrt(a * a + b * b)
            require(h * h == a * a + b * b)
            P = [(1, 0)]
            for _ in E:
                P.append(mul(P[-1], (a, b)))
            P = [mul(v, (h ** (len(E) - i), 0)) for i, v in enumerate(P)]
            A = [mul(v, P[sum((u >> i ^ u >> j) & 1 == 0 for i, j in E)]) for u, v in enumerate(A)]
            for i in range(n):
                A = [plus(mul(v, (c, 0)), mul(A[j ^ (1 << i)], (0, d))) for j, v in enumerate(A)]
            g = math.gcd(*(z for t in A for z in t))
            A = [(r // g, s // g) for r, s in A]
        p = list(map(norm, A))
        M = [
            [sum(t * (-1) ** ((a >> i ^ a >> j) & 1) for a, t in enumerate(p)) for j in range(n)]
            for i in range(n)
        ]
        U = M
        for k in range(1, n + 1):
            yield F(sum(U[i][i] for i in range(n)), sum(p) ** k)
            U = [[dot(v, w) for w in M] for v in U]

    for k, (t, u) in enumerate(zip(moments(G), moments(H)), 1):
        if t != u:
            return dict(moment=k, left=str(t), right=str(u))
    require(False)


if __name__ == "__main__":
    try:
        run()
    except Exception as exc:
        print("No certificate:", type(exc).__name__, file=sys.stderr)
        sys.exit(1)
