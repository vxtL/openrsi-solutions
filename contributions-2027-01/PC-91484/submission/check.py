"""Offline certificate checker for PC-91484. See README.md for scope."""

import json
import math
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


def point(v):
    return tuple(q(t) for t in arr(v, 2))


def certify(centers, masses, h, p, r):
    # All entries are rational except the inverse-cube factors.
    scale = 10**32
    fx = fy = a = b = c = F(0)
    force_error = F(0)
    for (u, v), mass in zip(centers, masses):
        x, y = u - p[0], v - p[1]
        t = x * x + y * y + h * h
        w2 = mass**2 / t**3
        w = F(math.isqrt((scale**2 * w2.numerator) // w2.denominator), scale)
        fx += w * x
        fy += w * y
        force_error += max(abs(x), abs(y)) / scale
        a += w * (3 * x * x / t - 1)
        b += w * (3 * x * y / t)
        c += w * (3 * y * y / t - 1)
    det = a * c - b * b
    need(det, "singular center approximation")
    inverse = max(abs(c) + abs(b), abs(a) + abs(b)) / abs(det)
    shift = max(abs(c * fx - b * fy), abs(a * fy - b * fx)) / abs(det)
    shift += inverse * force_error
    jac_entry_error = F(12, scale) + 48 * r * sum(masses) / h**4
    need(shift + 2 * inverse * jac_entry_error * r < r, "contraction not certified")


def check(a):
    fields(a, "centers masses h radius boxes")
    centers = [point(v) for v in arr(a["centers"], 3)]
    (x, y), (u, v), (w, z) = centers
    need((u - x) * (z - y) != (v - y) * (w - x), "collinear centers")
    masses = [q(t) for t in arr(a["masses"], 3)]
    h, r = q(a["h"]), q(a["radius"])
    need(min(masses + [h, r]) > 0)
    boxes = [point(v) for v in arr(a["boxes"], 1, 64)]
    for i, p in enumerate(boxes):
        for b in boxes[:i]:
            need(max(abs(x - y) for x, y in zip(p, b)) > 2 * r, "overlapping boxes")
        certify(centers, masses, h, p, r)
    return dict(distinct_at_least=len(boxes), refutes_seven=len(boxes) > 7)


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
