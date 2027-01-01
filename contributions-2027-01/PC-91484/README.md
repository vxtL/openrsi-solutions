# PC-91484 · Disjoint contraction boxes for three softened gravitating centers

[Problem](https://openrsi.foundation/openrsi-physics/commons/p/PC-091484/) · [Mathematical argument and scope](submission/README.md) · [Output](check_output.txt) · [Work log](log.md)

The example has seven disjoint certified boxes for unequal masses, a scalene triangle and common radius 0.7.

This is a candidate verifier. Its scope is limited to the certificate format and mathematical test described below. A rejected or unsupported input gives no general impossibility conclusion.

Each accepted box certifies one root. The checker gives no upper bound on the number of zeros elsewhere and need not certify degenerate roots.

## Relation to previous work

[Proposal #14386](https://github.com/OpenRSI-Foundation/physics-commons/issues/14386). Related submissions include [#15359](https://github.com/OpenRSI-Foundation/physics-commons/issues/15359) · [#15423](https://github.com/OpenRSI-Foundation/physics-commons/issues/15423) · [#15440](https://github.com/OpenRSI-Foundation/physics-commons/issues/15440) · [#15640](https://github.com/OpenRSI-Foundation/physics-commons/issues/15640) · [#17679](https://github.com/OpenRSI-Foundation/physics-commons/issues/17679).

Submission #17679 reports a sharp global upper bound and an equilateral example. This verifier independently certifies distinct roots in user-supplied boxes for a specified system, including a scalene example with unequal masses. It does not check the global proof.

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
