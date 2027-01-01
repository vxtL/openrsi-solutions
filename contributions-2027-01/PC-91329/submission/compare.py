#!/usr/bin/env python3
"""Exact comparison at example.json's center with the four-degree obstruction (#14079).

Independent integer arithmetic for THIS fixture. Not part of verify.py's inference.
"""

import json
from collections import Counter
from fractions import Fraction
from itertools import combinations, permutations
from pathlib import Path


def check(ok):
    if not ok:
        raise ArithmeticError("comparison precondition failed")


def axis_dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def axis_cross(a, b):
    x, y, z = a
    r, s, t = b
    return (y * t - z * s, z * r - x * t, x * s - y * r)


def auxiliary(a):
    # Every center axis has at least one nonzero horizontal component.
    x, y, _ = a
    check(x or y)
    unit = (y, -x, 0)
    return unit, axis_cross(a, unit), axis_dot(a, a)


def metric_checks(axes):
    all_angles = set()
    for column in zip(*axes):
        for a, b, c in combinations(column, 3):
            check(axis_dot(axis_cross(a, b), c) != 0)
        for a, b in combinations(column, 2):
            angle = Fraction(axis_dot(a, b) ** 2, axis_dot(a, a) * axis_dot(b, b))
            check(0 < angle < 1 and angle not in all_angles)
            all_angles.add(angle)
    return len(all_angles)


def parity(cols):
    return (-1) ** sum(x > y for x, y in combinations(cols, 2))


TERMS = [(perm, parity(perm)) for perm in permutations(range(4))]


def half_winding(axes, h, k, p, q, eps):
    r = 3 - p - q
    ex, ey, P = auxiliary(axes[h][p])
    fx, fy, Q = auxiliary(axes[k][q])
    D = P * Q

    # A pair (x,y) represents x+y sqrt(D), including square D.
    def sign(pair):
        x, y = pair
        if x * y < 0:
            return ((x > 0) - (x < 0)) * ((x * x > D * y * y) - (x * x < D * y * y))
        return (x + y > 0) - (x + y < 0)

    def add(a, b):
        return a[0] + b[0], a[1] + b[1]

    def sub(a, b):
        return a[0] - b[0], a[1] - b[1]

    def mul(a, b):
        return a[0] * b[0] + D * a[1] * b[1], a[1] * b[0] + a[0] * b[1]

    def times(t, a):
        return t * a[0], t * a[1]

    L = []
    for i, row in enumerate(axes):
        if i in (h, k):
            continue
        a, b = axis_dot(row[p], ex), axis_dot(row[p], ey)
        c, d = axis_dot(row[q], fx), eps * axis_dot(row[q], fy)
        L.append(
            [times(t, (D * a * c, -b * d)) for t in row[r]]
            + [times(t, (-D * b * c, -P * a * d)) for t in row[r]]
        )

    # Use signed Cramer coordinates in a fixed chart, retaining orientation.
    def det4(cols):
        value = (0, 0)
        for (i, j, k0, l), sgn in TERMS:
            a = mul(L[0][cols[i]], L[1][cols[j]])
            b = mul(L[2][cols[k0]], L[3][cols[l]])
            value = add(value, times(sgn, mul(a, b)))
        return value

    pivot = list(range(4))
    det = det4(pivot)
    check(sign(det) != 0)

    def kernel(free):
        vector = [times(-1, det4(pivot[:i] + [free] + pivot[i + 1 :])) for i in pivot]
        vector.extend([det if j == free else (0, 0) for j in (4, 5)])
        for row in L:
            residue = (0, 0)
            for a, b in zip(row, vector):
                residue = add(residue, mul(a, b))
            check(sign(residue) == 0)
        return vector

    def image(vector):
        first = second = (0, 0)
        for a, b in zip(vector[:3], vector[3:]):
            first = add(first, sub(mul(a, a), times(P, mul(b, b))))
            second = add(second, times(2, mul(a, b)))
        return first, second

    def cross(a, b):
        return sub(mul(a[0], b[1]), mul(a[1], b[0]))

    u, v = kernel(4), kernel(5)
    U, V = image(u), image(v)
    W = image([add(a, b) for a, b in zip(u, v)])
    center = [add(a, b) for a, b in zip(U, V)]
    cos_term = [sub(a, b) for a, b in zip(U, V)]
    sin_term = [sub(a, b) for a, b in zip(W, center)]
    area = cross(cos_term, sin_term)
    x = cross(center, sin_term)
    y = cross(cos_term, center)
    excess = sub(mul(area, area), add(mul(x, x), mul(y, y)))
    check(sign(area) != 0 and sign(excess) != 0)
    return sign(det) * sign(area) if sign(excess) > 0 else 0


def compare(axes):
    check(
        len(axes) == 6
        and all(
            len(row) == 3 and all(len(a) == 3 and all(type(x) is int for x in a) for a in row)
            for row in axes
        )
    )
    angles = metric_checks(axes)
    histogram = Counter()
    count = 0
    for h, k in permutations(range(6), 2):
        for p in range(3):
            scores = [
                half_winding(axes, h, k, p, q, eps) for q in range(3) if p != q for eps in (1, -1)
            ]
            check(sum(scores) == 0)
            histogram.update(scores)
            count += 1
    return {
        "distinct_squared_cosines": angles,
        "zero_sums": count,
        "half_winding_counts": dict(histogram),
    }


if __name__ == "__main__":
    data = json.loads(Path(__file__).with_name("example.json").read_text())
    print(json.dumps(compare(data["axes"]), sort_keys=True))
