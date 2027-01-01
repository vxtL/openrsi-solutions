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
eq(r["mixing_rank"], 8)
for i in range(3, 11):
    path = dict(order=i, edges=[[j, j + 1] for j in range(i - 1)], rank=(i + 1) // 2)
    eq(expect(path)["answers_existence"], False)
# C4 has two conjugate traveling modes at the same eigenvalue.
eq(expect(dict(order=4, edges=[[0, 1], [1, 2], [2, 3], [3, 0]], rank=2))["mixing_rank"], 2)
expect(dict(case, rank=2), False)
expect(dict(case, edges=case["edges"] + [[1, 0]]), False)
expect(dict(case, edges=case["edges"] + [[0, 0]]), False)
expect(dict(order=4, edges=[[0, 1], [1, 2], [2, 0]], rank=3), False)
print("PC-91380:", count, "checks passed")
