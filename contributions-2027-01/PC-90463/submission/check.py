"""Exact certificate replay. Only a matching local claim returns success."""

import json
import sys
from collections import Counter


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


PC = 90463


def solve(C):
    require(1 <= len(C) <= 128 and sum(map(len, C)) <= 10000)
    rows = [[] for _ in range(512)]
    for i, c in enumerate(C):
        require(len(c) > 0)
        taken = set()
        for z in c:
            t, a = vec(z, 2)
            require(0 <= t < 512 and t not in taken and a)
            taken.add(t)
            rows[t].append((i, a))

    def compress(x, z):
        m = Counter()
        for t, r in enumerate(rows):
            s = -1 if t & z else 1
            for i, a in r:
                for j, b in rows[t ^ x]:
                    m[i, j] += s * a * b
        require(all(i == j or not v for (i, j), v in m.items()))
        return [m[i, i] for i in range(len(C))]

    norms = compress(0, 0)
    require(min(norms) > 0)
    for i in range(9):
        for a, b in [(0, 1), (1, 0), (1, 1)]:
            v = compress(a << i, b << i)
            require(all(t * norms[0] == v[0] * s for t, s in zip(v, norms)))
    return dict(K=len(C), distance_at_least=2, checked=27)


if __name__ == "__main__":
    try:
        run()
    except Exception as exc:
        print("No certificate:", type(exc).__name__, file=sys.stderr)
        sys.exit(1)
