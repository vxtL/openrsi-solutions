"""Offline certificate checker for PC-91359. See README.md for scope."""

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


def unit(pair):
    x, y = map(q, arr(pair, 2))
    need(x * x + y * y == 1, "non-unit axis")
    return x, y


def check(a):
    fields(a, "alice bob weights lower_squared")
    x = [unit(p) for p in arr(a["alice"], 1, 18)]
    y = [unit(p) for p in arr(a["bob"], 1, 80)]
    m, n = len(x), len(y)
    w = [[integer(z, -(10**12), 10**12) for z in arr(row, n)] for row in arr(a["weights"], m)]
    need(any(any(row) for row in w))
    sums = [sum(row[j] for row in w) for j in range(n)]
    local = sum(map(abs, sums))
    # The final Alice sign is fixed positive. Enumerate the rest in Gray order.
    signs = [1] * m
    for k in range(1, 1 << (m - 1)):
        i = (k & -k).bit_length() - 1
        signs[i] *= -1
        sums = [s + 2 * signs[i] * aij for s, aij in zip(sums, w[i])]
        local = max(local, sum(map(abs, sums)))
    moments = [
        sum(w[i][j] * x[i][b] * y[j][b] for i in range(m) for j in range(n)) for b in range(2)
    ]
    score2 = sum(v * v for v in moments)
    target = q(a["lower_squared"])
    need(local > 0 and 0 <= target <= score2 / local**2, "lower bound not met")
    return dict(
        local=local,
        components=moments,
        ratio_squared=score2 / local**2,
        strict_violation=score2 > local**2,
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
