"""Exact certificate replay. Only a matching local claim returns success."""

import json
import sys
from itertools import combinations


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
        require(type(x) is int and abs(x) < 2**80)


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


PC = 10282


def graph(n, E):
    require(type(n) is int and type(E) is list)
    for e in E:
        i, j = vec(e, 2)
        require(0 <= i < j < n)
    require(len(set(map(tuple, E))) == len(E))
    return [sum(1 << (i ^ a ^ b) for a, b in E if i in (a, b)) for i in range(n)]


def bracket(p, q, n):
    return (wt((p >> n) & q) + wt((q >> n) & p)) % 2


def pivot(rows):
    basis = {}
    for x in rows:
        x = reduce_word(x, basis)
        if x:
            basis[x.bit_length() - 1] = x
    return basis


def reduce_word(x, basis):
    for i in sorted(basis, reverse=True):
        if x >> i & 1:
            x ^= basis[i]
    return x


def solve(x):
    m, E, P, G, D, W, T = x
    require(3 <= m <= 12 and m <= len(E) and type(D) is int and D > 0)
    graph(m, E)
    n = len(P)
    vec(P, n)
    require(1 <= n <= 40 and all(0 <= j < m for j in P))
    vec(G, len(G))
    require(1 <= len(G) <= 150 and all(0 < v < 4**n for v in G))
    require(all(not bracket(a, b, n) for a, b in combinations(G, 2)))
    r = len(pivot(G))
    H = (1 << (2 * n)) - 1

    def cut(mask):
        t = sum((1 + (1 << n)) << i for i, j in enumerate(P) if mask >> j & 1)
        return len(pivot([v & t for v in G])) + len(pivot([v & (H ^ t) for v in G])) - r

    loads = [0] * len(E)
    lower = 0
    require(len(W) <= 4096)
    for row in W:
        S, w = vec(row, 2)
        require(0 < S < 2**m - 1 and w >= 0)
        lower += w * cut(S)
        for e, (a, b) in enumerate(E):
            if (S >> a ^ S >> b) & 1:
                loads[e] += w
    require(max(loads) <= D)
    vec(T, m - 1)
    require(len(set(T)) == m - 1 and all(0 <= i < len(E) for i in T))
    costs = []
    for i in T:
        S = 1
        for _ in range(m):
            for j in T:
                a, b = E[j]
                if i != j and (S >> a | S >> b) & 1:
                    S |= 1 << a | 1 << b
        a, b = E[i]
        require((S >> a ^ S >> b) & 1)
        costs.append(cut(S))
    return dict(lower=(lower + D - 1) // D, tree_costs=costs, upper=sum(costs))


if __name__ == "__main__":
    try:
        run()
    except Exception as exc:
        print("No certificate:", type(exc).__name__, file=sys.stderr)
        sys.exit(1)
