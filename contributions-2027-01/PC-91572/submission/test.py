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
eq(r["entropy_upper"] > r["entropy_lower"], True)
expect(dict(case, depth=27), False)
expect(dict(case, depth=1, lower="59/100", upper="60/100"), False)
expect(dict(case, lower="59/100", upper="58/100"), False)
from check import D, half_log, root

eq(root(0, 0)[0], D // 3)
eq(root(1, 0)[0], D // 2)
eq(half_log(D)[0], 0)


# Direct recursion without pruning or memoization at small depths.
def raw(x, y, p, seen, left):
    points = [
        (i, j)
        for i, j in [(x, y + 1), (x, y - 1), (x + 1 - 2 * p, y)]
        if (i, j) >= (0, 0) and (i, j) not in seen
    ]
    if left == 0:
        return D // (1 + len(points)), -(-3 * D // (3 + len(points)))
    kids = [raw(i, j, 1 - p, seen | {(x, y)}, left - 1) for i, j in points]
    return D**2 // (D + sum(y for x, y in kids)), -(-(D**2) // (D + sum(x for x, y in kids)))


for d in range(9):
    for p in (0, 1):
        eq(root(p, d), raw(0, 0, p, set(), d))
print("PC-91572:", count, "checks passed")
