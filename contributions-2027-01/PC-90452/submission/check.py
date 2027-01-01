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


PC = 90452


def errors(n, r):
    for sites in combinations(range(n), r):
        for vals in product([1, 2, 3], repeat=r):
            yield sum(((t & 1) + ((t >> 1) << n)) << i for i, t in zip(sites, vals))


def solve(x):
    A, C = x
    n = 11
    vec(A, n)
    vec(C, len(C))
    require(1 <= len(C) <= 128 and len(set(C)) == len(C) and all(0 <= v < 2048 for v in A + C))
    require(all(not (v >> i & 1) for i, v in enumerate(A)))
    require(all((A[i] >> j & 1) == (A[j] >> i & 1) for i, j in combinations(range(n), 2)))
    D = {a ^ b for a, b in combinations(C, 2)}
    count = 0
    for r in [1, 2, 3]:
        for e in errors(n, r):
            count += 1
            a = e & 2047
            b = e >> n
            for j in range(n):
                if a >> j & 1:
                    b ^= A[j]
            if b:
                require(b not in D)
            else:
                require(all(wt((c ^ C[0]) & a) % 2 == 0 for c in C))
    require(count == 4983)
    return dict(K=len(C), distance_at_least=4, checked=count)


if __name__ == "__main__":
    try:
        run()
    except Exception as exc:
        print("No certificate:", type(exc).__name__, file=sys.stderr)
        sys.exit(1)
