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
eq(r["schmidt_lower"], 5)
eq(r["moments"][4], F(18, 25) ** 4)
expect(dict(case, f="19/25"), False)
expect(dict(case, ensemble=case["ensemble"][:-1]), False)
expect(dict(case, ensemble=[[-1, [[0, 0]]]]), False)
expect(dict(case, ensemble=[[1, [[0, 0]] * 6]]), False)
eq(expect(dict(f="1/2", ensemble=[[1, [[0, 0]]]]))["schmidt_lower"], 1)
u = [0, 1] + [0] * 14
expect(dict(f="1/2", ensemble=[[1, [[u, u]]]]))
expect(dict(f="1/2", ensemble=[[1, [[u, [0] * 16]]]]), False)
expect(dict(f=0, ensemble=[[1, [[3, 12]]]]))
from check import weight_vector

eq(weight_vector(["-149", 100, 0, 0]), (-149, 100, 0, 0))
expect(dict(f="1/2", ensemble=[[[0, "1/2", 0, 0], [[0, 0]]], [[1, "-1/2", 0, 0], [[0, 0]]]]))
expect(dict(f="1/2", ensemble=[[[0, 1, 0, 0], [[0, 0]]], [[1, -1, 0, 0], [[0, 0]]]]), False)
expect(dict(f="1/2", ensemble=[[[1, 0, 1, 0], [[0, 0]]]]), False)
expect(dict(case, f="endpoint"), False)
expect(dict(f="endpoint", ensemble=[[1, [[0, 0]] * 5]]), False)
print("PC-91399:", count, "checks passed")
