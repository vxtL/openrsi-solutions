"""Offline certificate checker for PC-91581. See README.md for scope."""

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


def parity(x):
    return bin(x).count("1") & 1


def check(a):
    fields(a, "m checks weights collision")
    m = integer(a["m"], 1, 15)
    rows = arr(a["checks"], 0, m - 1)
    k = m - len(rows)
    need(m + k <= 18, "quotient dimension too large")
    weights = [integer(x, 0, 10**15) for x in arr(a["weights"], 4)]
    norm = sum(weights)
    need(norm > 0 and 2 * sum(x * x for x in weights) <= norm * norm, "noise violates premise")
    basis = {}
    swapped = []

    def reduce(v):
        for j, row in basis.items():
            if v >> j & 1:
                v ^= row
        return v

    for row in rows:
        need(type(row) is str and len(row) == m and set(row) <= set("IXYZ"))
        x = sum(1 << i for i, ch in enumerate(row) if ch in "XY")
        z = sum(1 << i for i, ch in enumerate(row) if ch in "ZY")
        v = x | (z << m)
        need(all(not parity(v & t) for t in swapped), "anticommuting checks")
        v = reduce(v)
        need(v, "dependent checks")
        basis[v.bit_length() - 1] = v
        swapped.append(z | (x << m))
    dist = {0: 1}
    for i in range(m):
        x, z = 1 << i, 1 << (i + m)
        step = [(reduce(v), w) for v, w in zip((0, x, x ^ z, z), weights) if w]
        nxt = {}
        for old, mass in dist.items():
            for v, w in step:
                nxt[old ^ v] = nxt.get(old ^ v, 0) + mass * w
        dist = nxt
    hist = {}
    for v, mass in dist.items():
        s = tuple(parity(v & t) for t in swapped)
        tot, sq = hist.get(s, (0, 0))
        hist[s] = tot + mass, sq + mass * mass
    collision = sum(F(sq, tot) for tot, sq in hist.values()) / norm**m
    need(collision == q(a["collision"]), "wrong conditional collision")
    return dict(k=k, conditional=collision, syndromes=len(hist), violates=collision > F(1, 1 << k))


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
