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
eq(r["marginals"], 330)
eq(r["answers_existence"], False)
expect(dict(case, strength=5), False)
expect(dict(case, amplitudes=case["amplitudes"] + [case["amplitudes"][0]]), False)
expect(dict(case, amplitudes=[["0123", 1, 0]]), False)
ghz = [[str(j) * 11, 1, 0] for j in range(3)]
expect(dict(strength=1, amplitudes=ghz))
expect(dict(strength=2, amplitudes=ghz), False)
# The first site has flat populations but a pure state without the phases.
phase = [(1, 0), (0, 1), (-1, -1)]
rows = [[str(i) + str(j) * 10, *phase[i * j % 3]] for i in range(3) for j in range(3)]
expect(dict(strength=1, amplitudes=rows))
expect(dict(strength=1, amplitudes=[[r[0], 1, 0] for r in rows]), False)
print("PC-91634:", count, "checks passed")
