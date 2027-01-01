"""Regression tests including malformed and false certificates."""

import json
from copy import deepcopy
from pathlib import Path

from check import F, check, unique

case = json.loads(Path(__file__).with_name("example.json").read_text(), object_pairs_hook=unique)
count = 0


def expect(a, ok=True):
    global count
    try:
        out = check(deepcopy(a))
    except ValueError:
        if ok:
            raise
        count += 1
        return
    if not ok:
        raise AssertionError("invalid witness accepted")
    count += 1
    return out


def eq(x, y):
    global count
    if x != y:
        raise AssertionError((x, y))
    count += 1


for x in [False, None, [], {}, {**case, "extra": True}]:
    expect(x, False)
for k in case:
    expect({i: v for i, v in case.items() if i != k}, False)
    expect({**case, k: False}, False)
try:
    json.loads('{"bad":0, "bad":1}', object_pairs_hook=unique)
except ValueError:
    count += 1
else:
    raise AssertionError("duplicate key accepted")
r = expect(case)
eq(r["syndromes"], 16)
eq(r["violates"], False)
expect(dict(case, checks=["XIIII", "ZIIII"]), False)
expect(dict(case, checks=["XYIII", "XYIII"]), False)
expect(dict(case, checks=["IIIII"]), False)
expect(dict(case, weights=[1, 0, 0, 0]), False)
expect(dict(case, weights=[0] * 4), False)
expect(dict(case, collision=1), False)
eq(expect(dict(m=2, checks=["ZZ"], weights=[1] * 4, collision="1/4"))["k"], 1)
eq(expect(dict(m=3, checks=[], weights=[0, 1, 1, 0], collision="1/8"))["k"], 3)
eq(expect(dict(m=3, checks=["ZZI", "IZZ"], weights=[1, 0, 0, 1], collision="1/2"))["syndromes"], 1)
# Independent full enumeration, including every stabilizer product.
import itertools


def xor(x, y):
    return "".join("IXYZ"["IXYZ".index(u) ^ "IXYZ".index(v)] for u, v in zip(x, y))


group = ["IIIII"]
for g in case["checks"]:
    group.extend([xor(g, u) for u in group])
bins = {}
for v in itertools.product("IXYZ", repeat=5):
    s = tuple(
        sum(x != y and x != "I" and y != "I" for x, y in zip(v, u)) % 2 for u in case["checks"]
    )
    e = min(xor(v, w) for w in group)
    h = bins.setdefault(s, {})
    h[e] = h.get(e, 0) + 5 ** v.count("I")
eq(
    sum(F(sum(i * i for i in h.values()), sum(h.values())) for h in bins.values()) / 8**5,
    r["conditional"],
)
print("PC-91581:", count, "checks passed")
