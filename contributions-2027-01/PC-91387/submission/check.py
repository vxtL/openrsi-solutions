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


from fractions import Fraction as F


def plus(a, b):
    return a[0] + b[0], a[1] + b[1]


def sub(a, b):
    return a[0] - b[0], a[1] - b[1]


def times(x, a):
    return x * a[0], x * a[1]


def mul(a, b):
    return a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0]


def conj(a):
    return a[0], -a[1]


def norm(a):
    return a[0] ** 2 + a[1] ** 2


def herm(A):
    n = len(A)
    return all(A[i][j] == conj(A[j][i]) for i in range(n) for j in range(i + 1))


def matrix(v, n):
    require(type(v) == list and len(v) == n)
    require(
        all(
            type(r) == list
            and len(r) == n
            and all(type(z) == list and len(z) == 2 and all(type(x) == int for x in z) for z in r)
            for r in v
        )
    )
    a = [list(map(tuple, r)) for r in v]
    require(herm(a), "not Hermitian")
    return a


def psd(a):
    if not herm(a):
        return False
    div = 1
    while a:
        pivot = a[0][0][0]
        if pivot < 0:
            return False
        if pivot == 0:
            if any(z != Z for z in a[0]):
                return False
            a = [r[1:] for r in a[1:]]
            continue

        def entry(i, j):
            x, y = sub(times(pivot, a[i][j]), mul(a[i][0], a[0][j]))
            require(x % div == y % div == 0, "exact division failed")
            return x // div, y // div

        ids = range(1, len(a))
        a = [[entry(i, j) for j in ids] for i in ids]
        div = pivot
    return True


def square(a):
    return [[inner(s, r) for s in a] for r in a]


from itertools import combinations
from math import comb, isqrt


def up(n):
    return 0 if n == 0 else isqrt(n - 1) + 1


def enclosure(rows, labels, witness):
    n = len(rows)
    require(type(witness) == dict and set(witness) == {"Y", "denominator"})
    k = witness["denominator"]
    require(type(k) == int and k > 0)
    y = matrix(witness["Y"], n)
    require(psd(y), "root candidate must be positive semidefinite")
    y2 = square(y)
    r = 0
    for i, col in enumerate(rows):
        residue = [sub(times(k * k, inner(col, other)), y2[i][j]) for j, other in enumerate(rows)]
        r = max(r, sum(abs(x) + abs(z) for x, z in residue))
    delta = up(n * r)
    yf = up(sum(norm(z) for row in y for z in row))
    err = delta * (2 * yf + delta)
    value = sum(
        norm(z) for i, row in enumerate(y) for j, z in enumerate(row) if labels[i] != labels[j]
    )
    return F(max(0, value - err), k * k), F(value + err, k * k)


def check(obj):
    require(type(obj) == dict and set(obj) == {"states", "k", "roots"})
    states, k, roots = obj["states"], obj["k"], obj["roots"]
    require(
        type(states) == list and 3 <= len(states) <= 9 and type(k) == int and 2 <= k < len(states)
    )
    n = len(states)
    require(type(roots) == list and len(roots) == 1 + comb(n, k))
    require(all(type(g) == list and len(g) > 0 for g in states) and sum(map(len, states)) <= 24)
    require(type(states[0][0]) == list and 1 <= len(states[0][0]) <= 24)
    d = len(states[0][0])
    groups = [[vector(c, d) for c in g] for g in states]

    def interval(S, root):
        return enclosure(
            [x for i in S for x in groups[i]], [i for i in S for _ in groups[i]], root
        )

    lower, _ = interval(range(n), roots[0])
    total = sum(interval(s, r)[1] for s, r in zip(combinations(range(n), k), roots[1:]))
    b = total / comb(n - 2, k - 2)
    u = F(n - k, n)
    gap = lower - (1 + u) * b
    ok = gap > 0 and gap * gap > 4 * u * b * b
    return dict(
        accepted=ok,
        verdict="STRICT_VIOLATION" if ok else "INCONCLUSIVE",
        full_lower=str(lower),
        list_upper=str(b),
    )


if __name__ == "__main__":
    main(check)
