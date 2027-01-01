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


PC = 5142


def zero(exps, target):
    a = [0] * 20
    for j in exps:
        a[j % 20] += 1
    a[0] -= target
    for k in range(19, 7, -1):
        for i, t in enumerate([1, -1, 1, -1, 1]):
            a[k - 8 + 2 * i] -= a[k] * t
    return not any(a[:8])


def solve(B):
    require(1 <= len(B) <= 10)
    for A in B:
        require(len(A) == 10)
        for v in A:
            vec(v, 10)
        for v, w in combinations(A, 2):
            require(zero([a - b for a, b in zip(v, w)], 0))
    for A, C in combinations(B, 2):
        for v, w in product(A, C):
            d = [a - b for a, b in zip(v, w)]
            require(zero([a - b for a, b in product(d, repeat=2)], 10))
    return dict(bases_including_coordinates=1 + len(B))


if __name__ == "__main__":
    try:
        run()
    except Exception as exc:
        print("No certificate:", type(exc).__name__, file=sys.stderr)
        sys.exit(1)
