"""Exact certificate replay. Only a matching local claim returns success."""

import json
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


PC = 13637


def solve(x):
    w, M, f, a = x
    d = len(w)
    require(1 <= d <= 60 and len(M) == d)
    vec(w, d)
    vec(f, d)
    num, den = vec(a, 2)
    require(min(w) >= 0 and sum(w) > 0 and set(f) <= {0, 1} and 0 <= num < den and 2 * num != den)
    h = sum(M[0])
    require(h > 0)
    for r in M:
        vec(r, d)
        require(min(r) >= 0 and sum(r) == h)
    require([dot(w, c) for c in zip(*M)] == [h * v for v in w])
    s = sum(w)
    m = dot(w, f)
    require(m > 0)
    v = f
    for j in range(1, d + 2):
        v = [dot(r, v) for r in M]
        t = F(dot(v, [a * b for a, b in zip(w, f)]), s * h**j)
        require(t == F(m, s) ** 2 * (F(num, den) if j == 1 else 1))
    return dict(density_lower=str(F(m, s)), alpha=str(F(num, den)), all_lags=True)


if __name__ == "__main__":
    try:
        run()
    except Exception as exc:
        print("No certificate:", type(exc).__name__, file=sys.stderr)
        sys.exit(1)
