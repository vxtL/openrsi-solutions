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


PC = 8147


def solve(x):
    L, M, N = vec(x, 3)
    n = L * M * N
    require(min(x) >= 1 and n % 2 == 0 and n <= 28)
    c = Counter()
    cols = [[0, 0] for _ in range(L * M)]

    def go(m, t):
        if not m:
            require(t % 4 == 0)
            c[str(t // 4)] += 1
            return
        i = (m & -m).bit_length() - 1
        p = [i % L, i // L % M, i // (L * M)]
        v = (-1) ** (sum(p) % 2)
        for j, step in enumerate([1, L, L * M]):
            if p[j] + 1 == x[j] or not (m >> (i + step) & 1):
                continue
            free = m ^ (1 << i) ^ (1 << (i + step))
            if j == 2:
                go(free, t)
                continue
            cells = [cols[i % (L * M)], cols[(i + step) % (L * M)]]
            dt = sum(row[1 - j] for row in cells) * v * (1 - 2 * j)
            for row in cells:
                row[j] += v
            go(free, t + dt)
            for row in cells:
                row[j] -= v

    go((1 << n) - 1, 0)
    return dict(counts=dict(c), total=sum(c.values()))


if __name__ == "__main__":
    try:
        run()
    except Exception as exc:
        print("No certificate:", type(exc).__name__, file=sys.stderr)
        sys.exit(1)
