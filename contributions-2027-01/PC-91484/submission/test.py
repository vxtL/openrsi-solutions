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
eq(r["distinct_at_least"], 7)
eq(r["refutes_seven"], False)
expect(dict(case, h=0), False)
expect(dict(case, masses=[1, 0, 1]), False)
expect(dict(case, boxes=[case["boxes"][0]] * 2), False)
expect(dict(case, boxes=[[0, 0]]), False)
expect(dict(case, radius="1/1000000000000"), False)
expect(dict(case, centers=[[0, 1], [1, 1], [2, 1]]), False)
# Three weighted forces add exactly to zero at the origin.
u = dict(
    centers=[[1, 0], [0, 1], ["-3/5", "-4/5"]],
    masses=[3, 4, 5],
    h=2,
    radius="1/100000",
    boxes=[[0, 0]],
)
eq(expect(u)["distinct_at_least"], 1)
print("PC-91484:", count, "checks passed")
