"""Offline certificate checker for PC-91634. See README.md for scope."""

import itertools
import json
import math
import sys


def need(x, reason="invalid certificate"):
    if not x:
        raise ValueError(reason)


def integer(x, low, high):
    need(type(x) is int and low <= x <= high, "integer out of range")
    return x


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
    fields(a, "strength amplitudes")
    t = integer(a["strength"], 1, 5)
    terms = {}
    norm = 0
    for row in arr(a["amplitudes"], 1, 6000):
        word, x, y = arr(row, 3)
        need(type(word) is str and len(word) == 11 and set(word) <= set("012"))
        need(word not in terms)
        integer(x, -(10**18), 10**18)
        integer(y, -(10**18), 10**18)
        need(x or y)
        norm += x * x - x * y + y * y
        terms[word] = (x, y)
    d = 3**t
    need(norm % d == 0 and len(terms) >= d, "insufficient diagonal mass")
    budget = 6000000
    for sites in itertools.combinations(range(11), t):
        rest = [j for j in range(11) if j not in sites]
        diagonal, blocks = {}, {}
        for word, (x, y) in terms.items():
            i = "".join(word[j] for j in sites)
            k = "".join(word[j] for j in rest)
            diagonal[i] = diagonal.get(i, 0) + x * x - x * y + y * y
            blocks.setdefault(k, []).append((i, x, y))
        need(
            len(diagonal) == d and all(d * v == norm for v in diagonal.values()),
            "nonuniform diagonal",
        )
        gram = {}
        for block in blocks.values():
            budget -= len(block) * (len(block) - 1) // 2
            need(budget >= 0, "pair budget exceeded")
            for (i, x, y), (j, u, v) in itertools.combinations(sorted(block), 2):
                c, e = gram.get((i, j), (0, 0))
                gram[i, j] = c + x * u + y * v - x * v, e + y * u - x * v
        need(not any(c or e for c, e in gram.values()), "nonzero coherence")
    return dict(
        strength_at_least=t,
        marginals=math.comb(11, t),
        support=len(terms),
        answers_existence=t == 5,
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
