"""Offline certificate checker for PC-91535. See README.md for scope."""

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


def check(a):
    fields(a, "n edges parameter sign")
    n = integer(a["n"], 4, 18)
    pairs, edges = set(), []
    last = [-1] * n
    for j, entry in enumerate(arr(a["edges"], 0, 45)):
        u, v, w = arr(entry, 3)
        u, v = sorted([integer(u, 0, n - 1), integer(v, 0, n - 1)])
        need(u < v and (u, v) not in pairs)
        pairs.add((u, v))
        w = q(w)
        need(w > 0)
        edges.append((u, v, w.numerator, w.denominator))
        last[u] = last[v] = j
    # Keys retain the connectivity partition on live vertices and total k.
    dp = {(tuple(range(n)), n): 1}
    for j, (u, v, num, den) in enumerate(edges):
        fresh = {}
        live = [i for i in range(n) if i < 4 or last[i] > j]
        for (part, k), mass in dp.items():
            x, y = part[u], part[v]
            for on, weight in [(0, den), (1, num)]:
                rep, after = {}, [-1] * n
                for i in live:
                    t = x if on and part[i] == y else part[i]
                    after[i] = rep.setdefault(t, i)
                key = tuple(after), k - int(on and x != y)
                fresh[key] = fresh.get(key, 0) + mass * weight
        need(len(fresh) <= 30000, "frontier budget exceeded")
        dp = fresh
    bins = [[0] * (n + 1) for _ in range(4)]
    for (p, k), mass in dp.items():
        bins[int(p[0] == p[1]) + 2 * int(p[2] == p[3])][k] += mass
    d = [0] * (2 * n + 1)
    for i in range(n + 1):
        for j in range(n + 1):
            d[i + j] += bins[3][i] * bins[0][j] - bins[1][i] * bins[2][j]
    sign = integer(a["sign"], -1, 1)
    if a["parameter"] == "all":
        coeff = [
            sum(d[k] * math.comb(2 * n - k, j - k) for k in range(j + 1)) for j in range(2 * n + 1)
        ]
        if sign:
            need(
                any(coeff) and all(sign * x >= 0 for x in coeff),
                "no strict coefficient certificate",
            )
        else:
            need(not any(coeff))
        return dict(sign=sign, transformed=coeff, parameter="all")
    z = q(a["parameter"])
    need(0 < z < 1)
    value = sum(v * z**j for j, v in enumerate(d))
    total = sum(sum(row[k] for row in bins) * z**k for k in range(n + 1))
    need((value > 0) - (value < 0) == sign)
    return dict(sign=sign, covariance=value / total**2, parameter=z)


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
