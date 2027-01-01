# PC-91557 · Two-sided decay brackets from exact Hurwitz tests

[Problem](https://openrsi.foundation/openrsi-physics/commons/p/PC-091557/) · [Mathematical argument and scope](submission/README.md) · [Output](check_output.txt) · [Work log](log.md)

The two-mass control satisfies 0.01 below the decay rate and 0.25 as an inclusive upper bound.

This is a candidate verifier. Its scope is limited to the certificate format and mathematical test described below. A rejected or unsupported input gives no general impossibility conclusion.

The upper bound concerns one profile. No upper bound for the optimized rate or its limit follows.

## Relation to previous work

[Proposal #14382](https://github.com/OpenRSI-Foundation/physics-commons/issues/14382). Related submissions include [#15925](https://github.com/OpenRSI-Foundation/physics-commons/issues/15925) · [#15941](https://github.com/OpenRSI-Foundation/physics-commons/issues/15941).

The finite brackets in the proposal concern a fixed table of spring designs. This checker uses exact Hurwitz pivots for arbitrary rational stiffness lists of length 2 through 32. The upper endpoint applies only to the given chain.

## Files and reproduction

[check.py](submission/check.py) · [example.json](submission/example.json) · [test.py](submission/test.py)

Tested with Python 3.12. Run from this directory with assertions enabled unless the command explicitly uses optimization. The output file includes the expected exit codes.

```sh
cd submission
python3 -B check.py example.json
python3 -B test.py
python3 -B -O test.py
```

Xiaotian Li, Peking University (vxtL). OpenAI GPT-6 via Codex assisted with the derivation, implementation, testing and editing. The problem and prior contributions are credited above and in the linked argument. The text and data contributed here are available under CC BY 4.0 and the contributed code under Apache-2.0. Third-party sources retain their own terms.
