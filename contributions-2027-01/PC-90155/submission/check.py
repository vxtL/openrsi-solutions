"""Exact certificate replay. Only a matching local claim returns success."""

import json
import sys
from fractions import Fraction as F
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
        require(type(x) is int and abs(x) < 2**44)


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


PC = 90155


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


def support(x, n):
    return wt((x | (x >> n)) & ((1 << n) - 1))


def errors(n, r):
    for sites in combinations(range(n), r):
        for vals in product([1, 2, 3], repeat=r):
            yield sum(((t & 1) + ((t >> 1) << n)) << i for i, t in zip(sites, vals))


def solve(x):
    n, G = x
    require(1 <= n <= 22 and 1 <= len(G) <= 80)
    vec(G, len(G))
    require(all(0 < v < 4**n and support(v, n) <= 4 for v in G))
    require(all(not bracket(u, v, n) for u, v in combinations(G, 2)))
    B = pivot(G)
    require(len(B) < n)
    for r in range(1, 6):
        for t in errors(n, r):
            if all(not bracket(t, v, n) for v in B.values()) and reduce_word(t, B):
                return dict(k=n - len(B), distance=r, logical=t, ratio_squared=str(F(r * r, n)))
    require(False)


if __name__ == "__main__":
    try:
        run()
    except Exception as exc:
        print("No certificate:", type(exc).__name__, file=sys.stderr)
        sys.exit(1)
