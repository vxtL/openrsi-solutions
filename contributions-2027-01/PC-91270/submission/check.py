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


from math import gcd
from functools import reduce


def rank(rows):
    # Fraction-free echelon form of rows in Q^64, reduced by row gcd.
    piv = {}
    for row in rows:
        r = list(row)
        while any(r):
            h = next(i for i, x in enumerate(r) if x)
            g = reduce(gcd, r)
            r = [x // g for x in r]
            if h not in piv:
                piv[h] = r
                break
            v = piv[h]
            r = [x * v[h] - y * r[h] for x, y in zip(r, v)]
    return len(piv)


def projector(v):
    r = []
    for j, (a, b) in enumerate(v):
        for k in range(j):
            c, d = v[k]
            r.extend([a * c + b * d, b * c - a * d])
        r.append(a * a + b * b)
    return r


def targets():
    # Real Hermitian coordinates of the standard Pauli strings.
    for a in range(8):
        for b in range(8):
            if not 1 <= bin(a | b).count("1") <= 2:
                continue
            r = []
            for i in range(8):
                for j in range(i + 1):
                    z = (
                        0j
                        if (j ^ a) != i
                        else (1j ** bin(a & b).count("1")) * ((-1) ** bin(b & j).count("1"))
                    )
                    r.append(int(z.real))
                    if i != j:
                        r.append(int(z.imag))
            yield r


def evaluate(obj, n):
    require(type(obj) == list and len(obj) == n)
    rows = []
    for base in obj:
        require(type(base) == list and len(base) == 8)
        cols = [vector(row, 8) for row in base]
        require(
            all(inner(cols[i], cols[j]) == Z for i in range(8) for j in range(i)), "not a basis"
        )
        rows.extend(projector(v) for v in cols)
    r = rank(rows)
    s = rank(rows + list(targets()))
    return dict(
        accepted=r == s,
        verdict="SUFFICIENT" if r == s else "MISSING_DIRECTIONS",
        rank=r,
        augmented_rank=s,
        missing=s - r,
    )


def check(rows):
    return evaluate(rows, 6)


if __name__ == "__main__":
    main(check)
