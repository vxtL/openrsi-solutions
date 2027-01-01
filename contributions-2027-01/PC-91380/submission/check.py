"""Offline certificate checker for PC-91380. See README.md for scope."""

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


def rank(columns):
    # Each pivot cancels the current least row index and preserves integrality.
    pivots = {}
    for col in columns:
        v = {row: x for row, x in col.items() if x}
        while v:
            i = min(v)
            if i not in pivots:
                pivots[i] = v
                break
            u = pivots[i]
            z = {k: u[i] * v.get(k, 0) - v[i] * u.get(k, 0) for k in u.keys() | v.keys()}
            g = math.gcd(*z.values())
            v = {k: x // g for k, x in z.items() if x}
    return len(pivots)


def check(a):
    fields(a, "order edges rank")
    n = integer(a["order"], 3, 31)
    adj = [set() for _ in range(n)]
    for pair in arr(a["edges"], n - 1, n * (n - 1) // 2):
        i, j = [integer(x, 0, n - 1) for x in arr(pair, 2)]
        need(i != j and i not in adj[j], "loop or duplicate")
        adj[i].add(j)
        adj[j].add(i)
    todo, seen = [0], {0}
    while todo:
        fresh = adj[todo.pop()] - seen
        todo.extend(fresh)
        seen.update(fresh)
    need(len(seen) == n, "disconnected")
    columns = []
    for i, j in itertools.combinations(range(n), 2):
        v = {}
        for u, t, sign in [(i, j, 1), (j, i, -1)]:
            for k in adj[u]:
                key = (min(k, t), max(k, t))
                v[key] = v.get(key, 0) + sign * (2 if k == t else 1)
        columns.append(v)
    full = rank(columns)
    off = rank([{k: x for k, x in v.items() if k[0] != k[1]} for v in columns])
    r = n - full + off
    need(r == integer(a["rank"], 1, n), "incorrect rank")
    return dict(
        mixing_rank=r,
        full=full,
        off_diagonal=off,
        answers_existence=(n >= 5 and n % 2 == 1 and r == 2),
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
