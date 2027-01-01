"""Offline certificate checker for PC-91399. See README.md for scope."""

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


def vector(row):
    return [integer(x, -(10**12), 10**12) for x in arr(row, 16)]


def seed(spec):
    m = [[0] * 16 for _ in range(16)]
    for pair in arr(spec, 1, 5):
        a, b = arr(pair, 2)
        if type(a) is int and type(b) is int:
            m[integer(a, 0, 15)][integer(b, 0, 15)] += 1
        else:
            x, y = vector(a), vector(b)
            for i, u in enumerate(x):
                for j, v in enumerate(y):
                    m[i][j] += u * v
    norm = sum(x * x for row in m for x in row)
    need(norm > 0)
    moments = [F(0)] * 5
    for mask in range(16):
        s = bin(mask).count("1")
        sums = {}
        for i, row in enumerate(m):
            for j, x in enumerate(row):
                if not (i ^ j) & mask:
                    key = i & ~mask, j & ~mask
                    sums[key] = sums.get(key, 0) + x
        moments[s] += F(sum(x * x for x in sums.values()), (1 << s) * norm * math.comb(4, s))
    return moments


def weight_vector(raw):
    if type(raw) is not list:
        w = q(raw)
        need(w > 0)
        return (w, F(0), F(0), F(0))
    a = tuple(map(q, arr(raw, 4)))
    lo, hi = F(1), F(2)
    # Enclose the positive fourth root of 5. A failed sign test never passes.
    for _ in range(256):
        if sum(x * (lo if x > 0 else hi) ** j for j, x in enumerate(a)) > 0:
            return a
        z = (lo + hi) / 2
        if z**4 < 5:
            lo = z
        else:
            hi = z
    raise ValueError("uncertified weight sign")


def check(a):
    fields(a, "f ensemble")
    endpoint = a["f"] == "endpoint"
    target = [[F(0)] * 4 for _ in range(5)]
    if endpoint:
        for j in range(4):
            target[j][j] = F(1, 2**j)
        target[4][0] = F(5, 16)
        f = "endpoint"
    else:
        f = q(a["f"])
        need(0 <= f <= 1)
        for j in range(5):
            target[j][0] = f**j
    total = [[F(0)] * 4 for _ in range(5)]
    for item in arr(a["ensemble"], 1, 32):
        w, spec = arr(item, 2)
        weights = weight_vector(w)
        for j, y in enumerate(seed(spec)):
            for i, z in enumerate(weights):
                total[j][i] += y * z
    need(total == target, "Bell moments do not match")
    return dict(
        fidelity=f,
        moments=total if endpoint else [row[0] for row in total],
        schmidt_upper=5,
        schmidt_lower=math.ceil(16 * target[4][0]),
    )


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
