"""Bounded JSON certificate I/O. No dependencies, no imports from the submission."""

import json, os, stat, sys


def read(path):
    def invalid(*_):
        raise ValueError("noninteger number or more than 100 digits")

    def integer(s):
        return int(s) if len(s.lstrip("-")) <= 100 else invalid()

    def unique(pairs):
        if len(pairs) != len(dict(pairs)):
            raise ValueError("duplicate key")
        return dict(pairs)

    file = os.open(path, os.O_RDONLY | getattr(os, "O_NOFOLLOW", 0) | getattr(os, "O_NONBLOCK", 0))
    with os.fdopen(file, "rb") as stream:
        if not stat.S_ISREG(os.fstat(file).st_mode):
            raise ValueError("regular file required")
        data = stream.read(1048577)
    if len(data) > 1048576:
        raise ValueError("file exceeds one MiB")
    return json.loads(
        data.decode("utf8"),
        parse_constant=invalid,
        parse_float=invalid,
        parse_int=integer,
        object_pairs_hook=unique,
    )


def require(ok, why="invalid input"):
    if not ok:
        raise ValueError(why)


def main(run):
    try:
        require(len(sys.argv) == 2, "expected a single JSON file")
        result = run(read(sys.argv[1]))
    except (ValueError, RecursionError, OSError) as ex:
        print(json.dumps(dict(verdict="INVALID", message=str(ex))))
        raise SystemExit(2)
    print(json.dumps(result, sort_keys=True))
    raise SystemExit(0 if result["accepted"] else 1)


# Exact pairs in Z[i]. Overall scaling of each input ray is immaterial.
Z = (0, 0)


def vector(row, n):
    require(type(row) == list and len(row) == n, "wrong vector dimension")
    require(all(type(a) == list and len(a) == 2 and all(type(x) == int for x in a) for a in row))
    v = list(map(tuple, row))
    require(any(z != Z for z in v), "zero vector")
    return v


def inner(a, b):
    x = y = 0
    for (r, s), (u, v) in zip(a, b):
        x += r * u + s * v
        y += r * v - s * u
    return x, y


def pauli(v, a, b):
    w = []
    for j in range(len(v)):
        x, y = v[j ^ a]
        w.append((-x, -y) if bin((j ^ a) & b).count("1") % 2 else (x, y))
    return w


from math import comb
from fractions import Fraction as F


def mul(z, w):
    a, b = z
    c, d = w
    return a * c - b * d, a * d + b * c


def total(values):
    x = y = 0
    for a, b in values:
        x += a
        y += b
    return x, y


def product(x, y):
    return [[total(mul(z, w) for z, w in zip(r, c)) for c in zip(*y)] for r in x]


def reduced(v, i, j):
    rows = [
        [v[t | (a << i) | (b << j)] for t in range(len(v)) if not t & ((1 << i) | (1 << j))]
        for a in range(2)
        for b in range(2)
    ]
    return [[inner(y, x) for y in rows] for x in rows]


def charpoly(rho):
    signs = [-1, 1, 1, -1]

    def flip(i, j):
        a, b = rho[3 - i][3 - j]
        s = signs[i] * signs[j]
        return s * a, -s * b

    a = product(rho, [[flip(i, j) for j in range(4)] for i in range(4)])
    b = a
    traces = []
    cs = [1]
    for k in range(1, 5):
        t, s = total(b[i][i] for i in range(4))
        require(s == 0)
        traces.append(t)
        c = -sum(x * y for x, y in zip(cs, reversed(traces)))
        require(c % k == 0)
        cs.append(c // k)
        if k < 4:
            b = product(a, b)
    return cs[::-1]


def above(p, a, b):
    # Number of roots strictly above a/b, with multiplicities.
    values = [
        sum(comb(i, j) * p[i] * a ** (i - j) * b ** (4 - i) for i in range(j, 5)) for j in range(5)
    ]
    signs = [x > 0 for x in values if x]
    return sum(x != y for x, y in zip(signs, signs[1:]))


def concurrence(p, norm, bits=56):
    scale = 1 << bits

    def lower(index):
        lo, hi = 0, scale + 1
        while hi - lo > 1:
            mid = (lo + hi) // 2
            if above(p, (mid * norm) ** 2, scale**2) > index:
                lo = mid
            else:
                hi = mid
        return lo

    return F(max(0, lower(0) - sum(lower(i) + 1 for i in range(1, 4))), scale)


def bezier(p):
    return [
        sum(F(comb(j, i), comb(4, i)) * p[i] for i in range(min(j + 1, len(p)))) for j in range(5)
    ]


def split(row):
    lo = [row[0]]
    hi = [row[-1]]
    while len(row) > 1:
        row = [(x + y) / 2 for x, y in zip(row, row[1:])]
        lo.append(row[0])
        hi.append(row[-1])
    return lo, hi[::-1]


def separates(p, y):
    # q=(1-x)^2+x^2/2-P, r=(1-x)^2-2q.
    q = [1 - p, -2, F(3, 2)]
    r = [2 * p - 1, 2, -2]
    z = [y, -4, 4]
    h = [
        sum(z[i] * z[k - i] for i in range(3) if 0 <= k - i <= 2)
        - (32 * q[k - 2] if k >= 2 else 0)
        for k in range(5)
    ]
    stack = [(0, list(map(bezier, (q, r, z, h))))]
    nodes = 0
    while stack:
        depth, rows = stack.pop()
        nodes += 1
        q, r, z, h = rows
        if max(q) < 0 or max(r) < 0 or (min(z) > 0 and min(h) > 0):
            continue
        if any(q[j] >= 0 and r[j] >= 0 and (z[j] <= 0 or h[j] <= 0) for j in (0, -1)):
            return False
        if depth >= 192 or nodes >= 20000:
            return False
        stack.extend((depth + 1, side) for side in zip(*map(split, rows)))
    return True


def check(obj):
    require(type(obj) == list and len(obj) in {1 << k for k in range(5, 12)})
    v = vector(obj, len(obj))
    n = len(v).bit_length() - 3
    t = inner(v, v)[0]
    p = F(sum(x * x + y * y for row in reduced(v, n + 1, n) for x, y in row), t * t)
    score = sum(
        concurrence(charpoly(reduced(v, i, j)), t) ** 2 for i in (n, n + 1) for j in range(n)
    )
    ok = separates(p, score)
    return dict(
        accepted=ok,
        verdict="STRICT_VIOLATION" if ok else "INCONCLUSIVE",
        purity=str(p),
        score_lower=str(score),
    )


if __name__ == "__main__":
    main(check)
