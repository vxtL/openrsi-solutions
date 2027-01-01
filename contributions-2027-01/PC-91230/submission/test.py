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
eq(r["exceeds_proposed_bound_certified"], False)
expect(dict(case, lower_squared=10), False)
expect(dict(case, points=case["points"][:4]), False)
expect(dict(case, points=case["points"] + [case["points"][0]]), False)
import itertools

box = [list(v) for v in itertools.product((0, 2), (0, 4), (0, 6))]
eq(expect(dict(points=box, lower_squared=2))["ratio_squared"], 2)
# Shear preserving the plane and translation preserve the whitened result.
shear = [[2 * x + y + z - 5, y - z + 2, 3 * z + 1] for x, y, z in box]
eq(expect(dict(points=shear, lower_squared=2))["ratio_squared"], 2)
eq(expect(dict(points=box + [[1, 2, 3], [1, 0, 0]], lower_squared=2))["ratio_squared"], 2)
print("PC-91230:", count, "checks passed")
