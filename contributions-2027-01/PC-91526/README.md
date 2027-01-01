# PC-91526 · Rational witnesses against the four-qubit spike conjecture

[Problem](https://openrsi.foundation/openrsi-physics/commons/p/PC-091526/) · [Mathematical argument and scope](submission/README.md) · [Output](check_output.txt) · [Work log](log.md)

Integer Pauli sums determine the candidate fourth moment. Reduction modulo the spike cubic and the determinant of multiplication determine the exact sign of the gap, including equality.

This is a candidate verifier. Its scope is limited to the certificate format and mathematical test described below. A rejected or unsupported input gives no general impossibility conclusion.

No violating state is supplied.

## Relation to previous work

[Proposal #15290](https://github.com/OpenRSI-Foundation/physics-commons/issues/15290). Related submissions include [#15563](https://github.com/OpenRSI-Foundation/physics-commons/issues/15563) · [#16337](https://github.com/OpenRSI-Foundation/physics-commons/issues/16337).

The rank-two and rank-three results restrict the class of stabilizer decompositions. This test imposes no stabilizer-rank bound on the input and decides the comparison exactly for Gaussian-rational amplitude ratios.

## Files and reproduction

[check.py](submission/check.py) · [test_local.py](submission/test_local.py)

Tested with Python 3.12. Run from this directory with assertions enabled unless the command explicitly uses optimization. The output file includes the expected exit codes.

```sh
cd submission
python3 -B -m unittest -q
python3 -B -I check.py near.json  # expected rejection, exit 1
```

Xiaotian Li, Peking University (vxtL). OpenAI GPT-6 via Codex assisted with the derivation, implementation, testing and editing. The problem and prior contributions are credited above and in the linked argument. The text and data contributed here are available under CC BY 4.0 and the contributed code under Apache-2.0. Third-party sources retain their own terms.
