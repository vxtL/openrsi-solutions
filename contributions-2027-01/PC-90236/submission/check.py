"""Exact certificate replay. Only a matching local claim returns success."""

import json
import math
import sys
from functools import lru_cache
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
        require(type(x) is int and abs(x) <= 10**12)


def vec(x, n):
    require(type(x) is list and len(x) == n and all(type(i) is int for i in x))
    return x


def dot(x, y):
    require(len(x) == len(y))
    return sum(a * b for a, b in zip(x, y))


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


PC = 90236


def bracket(p, q, n):
    return (wt((p >> n) & q) + wt((q >> n) & p)) % 2


def solve(x):
    M, k = x
    require(len(M) == 16 and type(k) is int and 1 <= k <= 17)
    for r in M:
        vec(r, 16)
    h = dot(M[0], M[0])
    require(
        h > 0
        and all(dot(v, v) == h for v in M)
        and all(dot(a, b) == 0 for a, b in combinations(M, 2))
    )

    def canon(M):
        g = math.gcd(*(t for r in M for t in r))
        if next(t for r in M for t in r if t) < 0:
            g = -g
        return tuple(tuple(v // g for v in r) for r in M)

    def image(U, l):
        a = l & 15
        z = l >> 4
        w = [(-1) ** wt(z & i) for i in range(16)]
        P = [[w[j] * r[j ^ a] for j in range(16)] for r in U]
        return canon([[sum(map(int.__mul__, u, v)) for v in U] for u in P])

    def pauli(U):
        a = next(i for i, v in enumerate(U[0]) if v)
        if not all(abs(r[i ^ a]) == 1 and sum(map(abs, r)) == 1 for i, r in enumerate(U)):
            return False
        z = sum(int(U[1 << i][a ^ (1 << i)] < 0) << i for i in range(4))
        return all(r[i ^ a] == (-1) ** wt(i & z) for i, r in enumerate(U))

    @lru_cache(None)
    def level(U, j):
        if pauli(U):
            return True
        if j == 1:
            return False
        require(level.cache_info().misses < 4000)
        # C1 is a group, so generators suffice only when testing C2.
        L = [1 << a for a in range(8)] if j == 2 else range(1, 256)
        return all(level(image(U, l), j - 1) for l in L)

    U = canon(M)
    require(level(U, k))

    @lru_cache(None)
    def mask(l):
        p = image(U, l)
        return {
            a + 16 * z
            for a in range(16)
            for z in range(16)
            if sum((-1) ** wt(z & i) * p[i ^ a][i] for i in range(16))
        }

    @lru_cache(None)
    def extend(T):
        S = set()
        for i in T:
            for v in mask(i):
                if any(bracket(v, w, 4) for w in S):
                    return None
                S.add(v)
        if len(T) == 16:
            return sorted(T)
        for a in range(1, 256):
            if a not in T and all(not bracket(a, b, 4) for b in T):
                U = frozenset(a ^ b for b in T)
                if a != min(U):
                    continue
                v = extend(T | U)
                if v:
                    return v
        return None

    ans = extend(frozenset({0}))
    return dict(level_at_most=k, generalized=bool(ans), input_family=ans)


if __name__ == "__main__":
    try:
        run()
    except Exception as exc:
        print("No certificate:", type(exc).__name__, file=sys.stderr)
        sys.exit(1)
