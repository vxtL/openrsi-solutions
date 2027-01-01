# PC-90129 · Antipodal spectral witnesses for row operations

[Problem](https://openrsi.foundation/openrsi-physics/commons/p/PC-090129/) · [Mathematical argument and scope](submission/README.md) · [Output](check_output.txt) · [Work log](log.md)

The verified instance admits a spectrum invariant under negation. No measure or universal statement follows.

This is a candidate verifier. Its scope is limited to the certificate format and mathematical test described below. A rejected or unsupported input gives no general impossibility conclusion.



## Relation to previous work

[Proposal #1725](https://github.com/OpenRSI-Foundation/physics-commons/issues/1725). Related submissions include [#2013](https://github.com/OpenRSI-Foundation/physics-commons/issues/2013) · [#2030](https://github.com/OpenRSI-Foundation/physics-commons/issues/2030) · [#12374](https://github.com/OpenRSI-Foundation/physics-commons/issues/12374).

The original script in #1725 tests for an obstruction over all permutations. Here one explicit permutation and phase vector suffice to certify a positive instance by vanishing odd traces.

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
