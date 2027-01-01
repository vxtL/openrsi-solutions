"""Offline certificate checker for PC-91570. See README.md for scope."""

import itertools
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


from collections import defaultdict


def counts(n, factors):
    # Multiply linear forms. A monomial records total counts at the ports.
    poly = {(0,) * n: 1}
    for row in factors:
        new = defaultdict(int)
        for key, value in poly.items():
            for j, weight in enumerate(row):
                if weight:
                    out = key[:j] + (key[j] + 1,) + key[j + 1 :]
                    new[out] += value * weight
        poly = {k: v for k, v in new.items() if v}
    return poly


def cycles(p):
    seen = set()
    lengths = []
    for i in range(len(p)):
        if i in seen:
            continue
        start = len(seen)
        while i not in seen:
            seen.add(i)
            i = p[i]
        lengths.append(len(seen) - start)
    return tuple(sorted(lengths))


def character(part, lengths):
    # Three-variable Frobenius character formula.
    poly = {(0, 0, 0): 1}
    for r in lengths:
        new = defaultdict(int)
        for k, v in poly.items():
            for j in range(3):
                new[k[:j] + (k[j] + r,) + k[j + 1 :]] += v
        poly = new
    value = 0
    for p in itertools.permutations(range(3)):
        sign = (-1) ** sum(p[i] > p[j] for i in range(3) for j in range(i + 1, 3))
        index = tuple(part[i] + p[i] - i for i in range(3))
        value += sign * poly.get(index, 0)
    return value


def network(columns, n):
    m = [[integer(x, -(10**6), 10**6) for x in arr(row, n)] for row in arr(columns, n)]
    for x, y in itertools.combinations(m, 2):
        need(sum(a * b for a, b in zip(x, y)) == 0, "nonorthogonal columns")
    den = math.prod(sum(t * t for t in col) for col in m)
    need(den > 0)
    allowed = counts(n, m).keys()
    numerators = defaultdict(int)
    for p in itertools.permutations(range(n)):
        factors = [[u * v for u, v in zip(m[i], m[j])] for i, j in enumerate(p)]
        numerators[cycles(p)] += sum(v for k, v in counts(n, factors).items() if k in allowed)
    need(sum(numerators.values()) == den, "normalization")
    return {k: F(v, den) for k, v in numerators.items()}


def check(a):
    fields(a, "ports ensemble upper")
    n = integer(a["ports"], 2, 6)
    combined = defaultdict(F)
    total = F(0)
    for entry in arr(a["ensemble"], 1, 8):
        weight, cols = arr(entry, 2)
        w = q(weight)
        need(w > 0)
        total += w
        for k, v in network(cols, n).items():
            combined[k] += w * v
    need(total == 1)
    eigen = {}
    for b in range(n + 1):
        for c in range(b + 1):
            part = (n - b - c, b, c)
            if part[0] < b or not b:
                continue
            value = sum(v * character(part, k) for k, v in combined.items())
            value /= character(part, (1,) * n)
            need(0 <= value <= 1)
            eigen[str(part)] = value
    worst = max(eigen.values())
    need(worst <= q(a["upper"]) <= 1, "upper bound too small")
    return dict(ports=n, worst=worst, sectors=eigen)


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
