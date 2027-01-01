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
eq(r["sign"], 1)
expect(dict(case, sign=-1), False)
expect(dict(case, edges=case["edges"] + [[3, 0, 1]]), False)
expect(dict(case, edges=[[0, 1, 0]]), False)
expect(dict(case, parameter=1), False)
expect(dict(case, parameter="1/2"))
expect(dict(n=4, edges=[[0, 1, 1], [2, 3, 1]], parameter="all", sign=0))
p = dict(n=4, edges=[[0, 2, 1], [2, 1, 1], [1, 3, 1]], parameter="1/2", sign=1)
eq(expect(p)["covariance"], F(2, 3) ** 3 * F(1, 3))
expect(dict(p, sign=0), False)
print("PC-91535:", count, "checks passed")
