"""Offline certificate checker for PC-91572. See README.md for scope."""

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


from functools import lru_cache

D = 10**22


def ceil_div(a, b):
    return -(-a // b)


def root(parity, depth):
    width = 2 * depth + 5
    center = (width**2) // 2
    origin = 1 << center
    east = (1, 0, width, origin << width)
    west = (-1, 0, -width, origin >> width)
    vertical = [(0, 1, 1, origin << 1), (0, -1, -1, origin >> 1)]
    steps = [vertical + [east], vertical + [west]]
    masks = [
        sum(
            1 << (center + x * width + y)
            for x in range(-d, d + 1)
            for y in range(-d, d + 1)
            if abs(x) + abs(y) <= d
        )
        for d in range(depth + 1)
    ]

    @lru_cache(maxsize=140000)
    def rec(i, j, parity, left, seen):
        # Seen points are offsets from the current vertex. The coordinates
        # i,j are needed only for testing the unvisited lexicographic half-plane.
        children = []
        for u, v, shift, bit in steps[parity]:
            if (i + u > 0 or (i + u == 0 and j + v >= 0)) and not seen & bit:
                children.append((u, v, shift))
        if not left:
            deg = len(children)
            return D // (1 + deg), ceil_div(3 * D, 3 + deg)
        lo = hi = D
        for u, v, shift in children:
            past = seen | origin
            past = ((past >> shift) if shift > 0 else (past << (-shift))) & masks[left]
            r = min(i + u, left + 1)
            s = 0 if r > left else min(max(j + v, -left - 1), left + 1)
            a, b = rec(r, s, 1 - parity, left - 1, past)
            lo += a
            hi += b
        return D * D // hi, ceil_div(D * D, lo)

    answer = rec(0, 0, parity, depth, 0)
    rec.cache_clear()
    return answer


def half_log(r):
    z = F(D - r, D + r)
    need(0 <= z < 1)
    v = z
    total = F(0)
    for j in range(30):
        total += v / (2 * j + 1)
        v *= z * z
    return total, total + v / (61 * (1 - z * z))


def check(a):
    fields(a, "depth lower upper")
    d = integer(a["depth"], 0, 26)
    low, high = q(a["lower"]), q(a["upper"])
    need(0 <= low < high <= 1)
    intervals = [root(p, d) for p in (0, 1)]
    lo = sum(half_log(r)[0] for l, r in intervals)
    hi = sum(half_log(l)[1] for l, r in intervals)
    l = F(math.floor(lo * D), D)
    h = F(math.ceil(hi * D), D)
    need(low <= l <= h <= high, "interval too narrow")
    return dict(entropy_lower=l, entropy_upper=h, vacancy_numerators=intervals, denominator=D)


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
