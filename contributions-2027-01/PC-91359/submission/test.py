"""Regression tests including malformed and false certificates."""

import json
from copy import deepcopy
from pathlib import Path

from check import check, unique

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
eq(r["local"], 2)
eq(r["ratio_squared"], 1)
eq(r["strict_violation"], False)
expect(dict(case, lower_squared="101/100"), False)
expect(dict(case, alice=[[0, 1], [1, 1]]), False)
expect(dict(case, weights=[[0, 0]] * 2), False)
expect(dict(case, weights=[[0, 1]]), False)
from itertools import product

w = [[2, -7], [-9, 6], [3, 4], [0, -3], [-2, -1]]
v = expect(dict(case, weights=w, alice=[[1, 0]] * 5, lower_squared=0))
eq(
    v["local"],
    max(
        sum(w[i][j] * s[i] * s[5 + j] for i in range(5) for j in range(2))
        for s in product((-1, 1), repeat=7)
    ),
)
print("PC-91359:", count, "checks passed")
