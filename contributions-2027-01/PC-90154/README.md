# PC-90154 · Primal and dual commuting covers of a thresholded Pauli set

[Problem](https://openrsi.foundation/openrsi-physics/commons/p/PC-090154/) · [Mathematical argument and scope](submission/README.md) · [Output](check_output.txt) · [Work log](log.md)

Each feasible dual total divided by D lower bounds the cost by summing the cover constraints. Equal bounds prove an exact instance optimum. The sample uses a single qubit with two incompatible large expectations and does not settle uniform polynomial growth.

This is a candidate verifier. Its scope is limited to the certificate format and mathematical test described below. A rejected or unsupported input gives no general impossibility conclusion.



## Relation to previous work

[Proposal #1805](https://github.com/OpenRSI-Foundation/physics-commons/issues/1805). Related submissions include [#2193](https://github.com/OpenRSI-Foundation/physics-commons/issues/2193) · [#2275](https://github.com/OpenRSI-Foundation/physics-commons/issues/2275) · [#2831](https://github.com/OpenRSI-Foundation/physics-commons/issues/2831) · [#3335](https://github.com/OpenRSI-Foundation/physics-commons/issues/3335).

This verifier reconstructs the full threshold graph and checks both sides of its fractional cover problem for a specific real pure state. The general arguments in #2193 and #2831 do not give this instance optimum.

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
