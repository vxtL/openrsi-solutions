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
eq(r["worst"] < 1, True)
expect(dict(case, upper=0), False)
expect(dict(case, ensemble=[["1/2", case["ensemble"][0][1]]]), False)
expect(dict(ports=2, ensemble=[[1, [[1, 1], [1, 1]]]], upper=1), False)
expect(dict(ports=2, ensemble=[[1, [[0, 0], [0, 1]]]], upper=1), False)


def test_network(cols, error):
    eq(expect(dict(ports=len(cols), ensemble=[[1, cols]], upper=str(error)))["worst"], error)


test_network([[1, 1], [1, -1]], 0)
test_network([[1, 0], [0, 1]], 1)
test_network([[1, 1, 0], [1, -1, 0], [0, 0, 1]], F(1, 2))
from check import character

eq(character((3, 1, 1), (1,) * 5), 6)
eq(character((2, 1, 0), (3,)), -1)
print("PC-91570:", count, "checks passed")
