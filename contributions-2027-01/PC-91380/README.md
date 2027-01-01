# PC-91380 · Average mixing rank from a pair of integer commutator ranks

[Problem](https://openrsi.foundation/openrsi-physics/commons/p/PC-091380/) · [Mathematical argument and scope](submission/README.md) · [Output](check_output.txt) · [Work log](log.md)

The example certifies rank eight for a path of order fifteen. Its two auxiliary ranks are 105 and 98.

This is a candidate verifier. Its scope is limited to the certificate format and mathematical test described below. A rejected or unsupported input gives no general impossibility conclusion.

Only a connected simple graph of odd order greater than three and rank two would answer the existence question.

## Relation to previous work

[Proposal #13552](https://github.com/OpenRSI-Foundation/physics-commons/issues/13552). Related submissions include [#14586](https://github.com/OpenRSI-Foundation/physics-commons/issues/14586) · [#15467](https://github.com/OpenRSI-Foundation/physics-commons/issues/15467) · [#16235](https://github.com/OpenRSI-Foundation/physics-commons/issues/16235) · [#16509](https://github.com/OpenRSI-Foundation/physics-commons/issues/16509) · [#16774](https://github.com/OpenRSI-Foundation/physics-commons/issues/16774).

The spectral calculation linked from #13552 uses a minimal polynomial. This verifier takes an edge list and compares two integer commutator ranks without computing eigenvalues or a minimal polynomial.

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
