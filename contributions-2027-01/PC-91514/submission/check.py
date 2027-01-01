"""PC-91514. Exact volume centroid and unstable count for rational convex hulls."""

from fractions import Fraction
from itertools import combinations


def read_certificate(path, name, size):
    import json, os, stat

    def reject(*_):
        raise ValueError("use integers of at most 128 digits")

    def unique(pairs):
        if len(dict(pairs)) != len(pairs):
            raise ValueError("duplicate key")
        return dict(pairs)

    def integer(s):
        return int(s) if len(s.lstrip("-")) <= 128 else reject()

    fd = os.open(path, os.O_RDONLY | getattr(os, "O_NONBLOCK", 0) | getattr(os, "O_NOFOLLOW", 0))
    with os.fdopen(fd, "rb") as f:
        if not stat.S_ISREG(os.fstat(fd).st_mode):
            raise ValueError("not a regular file")
        data = f.read(65537)
    if len(data) > 65536:
        raise ValueError("input too long")
    obj = json.loads(
        data.decode("utf-8"),
        parse_float=reject,
        parse_int=integer,
        parse_constant=reject,
        object_pairs_hook=unique,
    )
    if type(obj) != dict or set(obj) != {name} or type(obj[name]) != list:
        raise ValueError("expected a single " + name + " array")
    rows = obj[name]
    if not all(
        type(v) == list and len(v) == size and all(type(n) == int for n in v) for v in rows
    ):
        raise ValueError("invalid row or noninteger field")
    return rows


def diff(a, b):
    return tuple(i - j for i, j in zip(a, b))


def dot(a, b):
    return sum(i * j for i, j in zip(a, b))


def cross(a, b):
    return tuple(a[k - 2] * b[k - 1] - a[k - 1] * b[k - 2] for k in range(3))


def polygon(points, normal):
    # Drop a coordinate transverse to the supporting plane, then find its 2-D convex hull.
    k = next(i for i, z in enumerate(normal) if z)

    def key(x):
        return (x[k - 2], x[k - 1])

    def lower(seq):
        stack = []
        for p in seq:
            while len(stack) > 1 and cross(diff(stack[-1], stack[-2]), diff(p, stack[-2]))[k] <= 0:
                stack.pop()
            stack.append(p)
        return stack[:-1]

    order = sorted(points, key=key)
    return lower(order) + lower(order[::-1])


def analyse(vertices):
    v = list(map(tuple, vertices))
    if not 4 <= len(v) <= 32 or len(set(v)) != len(v):
        raise ValueError("require 4 to 32 distinct points")
    planes = {}
    for a, b, c in combinations(v, 3):
        n = cross(diff(b, a), diff(c, a))
        if not any(n):
            continue
        sides = [dot(n, diff(p, a)) for p in v]
        if min(sides) < 0 < max(sides):
            continue
        if not any(sides):
            raise ValueError("flat hull")
        face = tuple(p for p, s in zip(v, sides) if not s)
        planes[face] = n
    if not planes:
        raise ValueError("dimension less than three")
    facets = [polygon(f, n) for f, n in planes.items()]
    if {p for f in facets for p in f} != set(v):
        raise ValueError("redundant point")
    root = v[0]
    volume6 = 0
    moment = [0, 0, 0]
    for face in facets:
        a = face[0]
        for b, c in zip(face[1:], face[2:]):
            dv = abs(dot(diff(a, root), cross(diff(b, root), diff(c, root))))
            volume6 += dv
            for j in range(3):
                moment[j] += dv * (root[j] + a[j] + b[j] + c[j])
    if not volume6:
        raise ValueError("zero volume")
    centroid = [Fraction(m, 4 * volume6) for m in moment]
    margins = [max(dot(diff(q, p), diff(p, centroid)) for q in v if q != p) for p in v]
    unstable = [i for i, x in enumerate(margins) if x < 0]
    return dict(
        accepted=len(unstable) == 1,
        verdict="UPPER_BOUND" if len(unstable) == 1 else "REJECTED",
        count=len(v),
        facets=len(facets),
        volume6=volume6,
        centroid=list(map(str, centroid)),
        unstable=unstable,
        maximum_dot_products=list(map(str, margins)),
    )


def check(path):
    return analyse(read_certificate(path, "vertices", 3))


if __name__ == "__main__":
    import sys, json

    try:
        if len(sys.argv) != 2:
            raise ValueError("provide one certificate path")
        answer = check(sys.argv[1])
    except (OSError, ValueError, RecursionError) as exc:
        print(json.dumps(dict(verdict="INVALID", message=str(exc))))
        raise SystemExit(2)
    print(json.dumps(answer, sort_keys=True))
    raise SystemExit(0 if answer["accepted"] else 1)
