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
eq(r["circuit_probabilities"][4], F(4, 625))
eq(r["circuit_probabilities"][6], F(44, 5**6))
eq(sum(r["circuit_probabilities"][1::2]), 0)
eq(r["theta_upper"] + sum(r["circuit_probabilities"]), 1)
expect(dict(case, length=3), False)
expect(dict(case, length=7), False)
expect(dict(case, length=4, upper="99/100"), False)
eq(expect(dict(length=4, upper="621/625"))["theta_upper"], F(621, 625))
print("PC-91516:", count, "checks passed")
