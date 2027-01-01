"""Fixed examples. This diagnostic driver cannot issue an official success verdict."""

import json
from fractions import Fraction as Q
from pathlib import Path
import verify as v

HERE = Path(__file__).resolve().parent
CASES = {
    "saddle": (Q("1.4"), Q(".3"), 1),
    "near18": (Q("1.3999769102"), Q(".3"), 18),
    "near115": (
        Q("1.39999999999999999999968839903277301984563091568983"),
        Q("0.29999999999999999999944845519288458244332946957783"),
        115,
    ),
}


def run(name, repeat=1):
    blob = (HERE / (name + ".json")).read_bytes()
    c, r, S = v.parse(blob)
    a, b, p = CASES[name]
    v.require(len(c) == p, "fixture length")
    v.require(all(abs(c[0] - c[i]) > r[0] + r[i] for i in range(1, p)), "least period")
    data = json.loads(blob)
    data["centers"] *= repeat
    data["radii"] *= repeat
    expanded = json.dumps(data).encode()
    try:
        v.verify(expanded)
    except v.Inconclusive as exc:
        refusal = str(exc)
    else:
        raise ArithmeticError("fixture unexpectedly passed the official verifier")

    c2, r2, S2 = v.parse(expanded)
    out = v.analyze(c2, r2, S2, a, b)
    v.require(out["strict_jury"] == (name != "saddle"), "unexpected diagnostic result")
    if name == "near115":
        # A cyclic shift makes the cancellation in the trace especially demanding.
        _, factors = v.make_blocks(c, r, S, a, b)
        shifted = factors[22:] + factors[:22]
        M = v.product(shifted, 0, p, S)
        v.require(M[2][0] * M[2][1] > 0, "entry enclosure crossed zero")
        floor = min(map(abs, M[2])) // S
        v.require(floor > 10**25, "amplification check")
        out["base_shift22_entry_abs_lower"] = floor
        v.require(v.magnitude(v.trace(M)) < S, "shifted trace too wide")
    if name == "saddle":
        v.require(out["trace_ppm"][1] < -700000, "expected a saddle")
    return dict(
        case=name,
        repetitions=repeat,
        official_refusal=refusal,
        diagnostic=out,
        parameters=[str(a), str(b)],
    )


if __name__ == "__main__":
    for case, repetitions in [("saddle", 1), ("near18", 1), ("near115", 1), ("near115", 32)]:
        print(json.dumps(run(case, repetitions), sort_keys=True))
