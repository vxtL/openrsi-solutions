# PC-91581 · Conditional logical collision probability by exact coset convolution

[Problem](https://openrsi.foundation/openrsi-physics/commons/p/PC-091581/) · [Mathematical argument and scope](submission/README.md) · [Output](check_output.txt) · [Work log](log.md)

The five-qubit example has sixteen populated syndromes and collision probability 1295/3968. A separate enumeration reproduces the fraction.

This is a candidate verifier. Its scope is limited to the certificate format and mathematical test described below. A rejected or unsupported input gives no general impossibility conclusion.

One admissible violation would refute the implication. The supplied example satisfies it.

## Relation to previous work

[Proposal #15752](https://github.com/OpenRSI-Foundation/physics-commons/issues/15752). Related submissions include [#15852](https://github.com/OpenRSI-Foundation/physics-commons/issues/15852) · [#16049](https://github.com/OpenRSI-Foundation/physics-commons/issues/16049) · [#16461](https://github.com/OpenRSI-Foundation/physics-commons/issues/16461) · [#17011](https://github.com/OpenRSI-Foundation/physics-commons/issues/17011) · [#17421](https://github.com/OpenRSI-Foundation/physics-commons/issues/17421).

The input checks may use mixed axes outside the one-axis result of #15852 and the special two-check families of #17421. The checker evaluates an individual code at a specified admissible rational law, including atypical cases not determined by #17011.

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
