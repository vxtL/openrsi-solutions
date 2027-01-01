"""Offline certificate checker for PC-91230. See README.md for scope."""

import itertools
import json
import re
import sys
from fractions import Fraction as F


def need(x, reason="invalid certificate"):
    if not x:
        raise ValueError(reason)


def integer(x, low, high):
    need(type(x) is int and low <= x <= high, "integer out of range")
    return x


def q(x):
    if type(x) is int:
        return F(integer(x, -(10**40), 10**40))
    need(
        type(x) is str and re.fullmatch(r"-?[0-9]{1,40}(/[1-9][0-9]{0,39})?", x),
        "expected a rational",
    )
    return F(x)


def arr(x, low, high=None):
    need(
        type(x) is list and low <= len(x) <= (low if high is None else high), "invalid list length"
    )
    return x


def fields(a, names):
    need(type(a) is dict and set(a) == set(names.split()), "wrong keys")


def unique(pairs):
    result = dict(pairs)
    need(len(result) == len(pairs), "repeated key")
    return result


def sub(x, y):
    return tuple(a - b for a, b in zip(x, y))


def dot(x, y):
    return sum(a * b for a, b in zip(x, y))


def cross(x, y):
    return tuple(x[i - 2] * y[i - 1] - x[i - 1] * y[i - 2] for i in range(3))


def triangulate(points):
    seen = set()
    for a, b, c in itertools.combinations(points, 3):
        n = cross(sub(b, a), sub(c, a))
        if not any(n):
            continue
        level = [dot(n, sub(p, a)) for p in points]
        if min(level) < 0 < max(level):
            continue
        face = tuple(p for p, z in zip(points, level) if not z)
        need(len(face) < len(points), "flat hull")
        if face in seen:
            continue
        seen.add(face)
        # Drop a coordinate to identify the planar convex hull.
        i = next(j for j in range(3) if n[j])
        order = sorted(face, key=lambda p: (p[i - 2], p[i - 1]))

        def chain(pts):
            h = []
            for p in pts:
                while len(h) > 1 and cross(sub(h[-1], h[-2]), sub(p, h[-1]))[i] <= 0:
                    h.pop()
                h.append(p)
            return h[:-1]

        boundary = chain(order) + chain(reversed(order))
        for j in range(1, len(boundary) - 1):
            yield boundary[0], boundary[j], boundary[j + 1]


def projected_metric(points):
    # Sum moments of the cones from the interior arithmetic mean.
    area, volume, first = [], 0, [0] * 3
    second = [[0] * 3 for _ in range(3)]
    for a, b, c in triangulate(points):
        normal = cross(sub(b, a), sub(c, a))
        w = abs(dot(a, normal))
        need(w > 0)
        volume += w
        if normal[:2] != (0, 0):
            area.append(normal[:2])
        t = [sum(row) for row in zip(a, b, c)]
        for i in range(3):
            first[i] += w * t[i]
            for j in range(3):
                second[i][j] += w * (t[i] * t[j] + sum(p[i] * p[j] for p in (a, b, c)))
    need(volume > 0 and area)
    C = [[4 * volume * second[i][j] - 5 * first[i] * first[j] for j in range(3)] for i in range(3)]
    a = C[1][1] * C[2][2] - C[1][2] ** 2
    b = C[0][2] * C[1][2] - C[0][1] * C[2][2]
    c = C[0][0] * C[2][2] - C[0][2] ** 2
    need(a > 0 and a * c > b * b)
    return area, a, b, c


def check(data):
    fields(data, "points lower_squared")
    pts = [
        tuple(integer(t, -(10**12), 10**12) for t in arr(v, 3)) for v in arr(data["points"], 4, 30)
    ]
    need(len(set(pts)) == len(pts))
    s = [sum(row) for row in zip(*pts)]
    area, a, b, c = projected_metric([sub([len(pts) * x for x in v], s) for v in pts])
    lows, highs = [], []
    for u, v in area:
        x, y = -v, u
        levels = [x * i + y * j for i, j in area]
        lows.append(F(sum(map(abs, levels)) ** 2, a * x * x + 2 * b * x * y + c * y * y))
        for side in (-1, 1):
            U = V = 0
            for (i, j), level in zip(area, levels):
                sign = 1 if (level or side * (u * i + v * j)) > 0 else -1
                U += sign * i
                V += sign * j
            highs.append(F(c * U * U - 2 * b * U * V + a * V * V, a * c - b * b))
    ratio = max(highs) / min(lows)
    need(1 <= q(data["lower_squared"]) <= ratio, "insufficient ratio")
    # Positive coefficients make interval evaluation particularly simple.
    lo, hi = F(0), F(2)
    for _ in range(120):
        z = (lo + hi) / 2
        if 4 * z**5 + 29 * z**4 + 60 * z**3 + 26 * z**2 - 48 * z - 51 < 0:
            lo = z
        else:
            hi = z
    bound = (3 * hi**4 + 20 * hi**3 + 62 * hi**2 + 92 * hi + 43) / (
        2 * (lo + 2) * (lo**3 + 2 * lo**2 + 3 * lo + 4)
    )
    return dict(ratio_squared=ratio, exceeds_proposed_bound_certified=ratio > bound)


if __name__ == "__main__":
    try:
        need(len(sys.argv) == 2, "usage: python3 check.py example.json")
        with open(sys.argv[1], "rb") as f:
            data = f.read(1000001)
        need(len(data) <= 1000000, "file too large")
        print(
            json.dumps(
                check(json.loads(data, object_pairs_hook=unique)),
                default=str,
                sort_keys=True,
                allow_nan=False,
            )
        )
    except (
        ValueError,
        OSError,
        TypeError,
        ArithmeticError,
        IndexError,
        KeyError,
        RecursionError,
    ) as exc:
        print("NO CERTIFICATE:", str(exc)[:160], file=sys.stderr)
        sys.exit(1)
