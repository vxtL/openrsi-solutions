"""Offline certificate checker for PC-91516. See README.md for scope."""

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


def closed_mass(limit):
    # Incoming port at first visited site is -x. The initial +x port
    # at the origin is still eligible for the eventual closing match.
    moves = [(1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)]
    mass = [0] * (limit + 1)
    used = {}
    budget = 10000000

    def visit(p, incoming, n, weight):
        nonlocal budget
        x, y, z = p
        if abs(x) + abs(y) + abs(z) > limit - n:
            return
        budget -= 1
        need(budget >= 0, "branch budget")
        prior = used.get(p, 0)
        need(not prior & (1 << incoming))
        taken = prior | (1 << incoming)
        ways = 6 - bin(taken).count("1")
        need(ways in (1, 3, 5))
        weight *= 15 // ways
        if p == (0, 0, 0):
            need(not taken & 1)
            mass[n] += weight
        if n == limit:
            return
        for j, (dx, dy, dz) in enumerate(moves):
            if taken & (1 << j) or (p == (0, 0, 0) and j == 0):
                continue
            # All four first-step deflections are equivalent by symmetry.
            if n == 1 and j > 2:
                continue
            used[p] = taken | (1 << j)
            visit(
                (x + dx, y + dy, z + dz), j ^ 1, n + 1, 4 * weight if n == 1 and j == 2 else weight
            )
        if prior:
            used[p] = prior
        else:
            del used[p]

    visit((1, 0, 0), 1, 1, 1)
    return [F(w, 15**j) for j, w in enumerate(mass)]


def check(a):
    fields(a, "length upper")
    n = integer(a["length"], 4, 14)
    need(n % 2 == 0)
    masses = closed_mass(n)
    upper = 1 - sum(masses)
    need(upper <= q(a["upper"]) <= 1, "upper bound not certified")
    return dict(theta_upper=upper, circuit_probabilities=masses)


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
