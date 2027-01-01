"""Exact certificate replay. Only a matching local claim returns success."""

import json
import math
import sys
from collections import Counter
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


PC = 90516


def graph(n, E):
    require(type(n) is int and type(E) is list)
    for e in E:
        i, j = vec(e, 2)
        require(0 <= i < j < n)
    require(len(set(map(tuple, E))) == len(E))
    return [sum(1 << (i ^ a ^ b) for a, b in E if i in (a, b)) for i in range(n)]


def solve(x):
    n, G, H = x
    require(1 <= n <= 24)

    def adj(E):
        A = graph(n, E)
        return sum(wt(A[i] & A[j]) for i, j in E) // 3

    t, u = adj(G), adj(H)

    def moments(E):
        start = tuple(range(n))
        C = {start: 1}
        for k in range(1, min(math.factorial(n) // 2, 140) + 1):
            require(len(C) * len(E) <= 1800000)
            D = Counter()
            for p, f in C.items():
                for i, j in E:
                    q = list(p)
                    q[i], q[j] = q[j], q[i]
                    D[tuple(q)] += f
            C = D
            yield 2 * k, sum(v * v for v in C.values())

    mu = [1]
    # Exact LDL factors of the Hankel matrix of the squared spectrum.
    rows = [[F(1)]]
    piv = [F(1)]
    for (k, v), (_, w) in zip(moments(G), moments(H)):
        if v != w:
            return dict(triangles=[t, u], equal=False, first_moment=k, returns=[v, w])
        mu.append(v)
        if len(mu) % 2:
            i = len(piv)
            L = []
            for j in range(i):
                v = mu[i + j] - sum(L[a] * rows[j][a] * piv[a] for a in range(j))
                L.append(v / piv[j])
            p = mu[2 * i] - sum(y * y * z for y, z in zip(L, piv))
            require(p >= 0)
            if p == 0:
                return dict(triangles=[t, u], equal=True, counterexample=t != u, squared_support=i)
            rows.append(L + [F(1)])
            piv.append(p)
    require(2 * (len(mu) - 1) >= math.factorial(n) - 1)
    return dict(triangles=[t, u], equal=True, counterexample=t != u)


if __name__ == "__main__":
    try:
        run()
    except Exception as exc:
        print("No certificate:", type(exc).__name__, file=sys.stderr)
        sys.exit(1)
