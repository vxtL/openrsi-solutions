# PC-90147 · Checking a dimension-three seven-qubit error-correcting subspace

[Problem](https://openrsi.foundation/openrsi-physics/commons/p/PC-090147/) · [Mathematical argument and scope](submission/README.md) · [Output](check_output.txt) · [Work log](log.md)

The verifier tests the full compressed matrices of all 210 nonidentity Paulis of weight at most two. Diagonal scalars may be nonzero and the columns need no stabilizer description.

This is a candidate verifier. Its scope is limited to the certificate format and mathematical test described below. A rejected or unsupported input gives no general impossibility conclusion.

The positive control is smaller than the requested code. No three-dimensional construction is claimed.

## Relation to previous work

[Proposal #1803](https://github.com/OpenRSI-Foundation/physics-commons/issues/1803). Related submissions include [#2017](https://github.com/OpenRSI-Foundation/physics-commons/issues/2017) · [#2176](https://github.com/OpenRSI-Foundation/physics-commons/issues/2176).

The structural exclusions concern Pauli stabilizers. This verifier checks three explicit orthogonal columns directly, allowing nonzero scalar compressions and requiring no stabilizer presentation.

## Files and reproduction

[check.py](submission/check.py) · [test_local.py](submission/test_local.py)

Tested with Python 3.12. Run from this directory with assertions enabled unless the command explicitly uses optimization. The output file includes the expected exit codes.

```sh
cd submission
python3 -B -m unittest -q
python3 -B -I check.py negative.json  # expected rejection, exit 1
```

Xiaotian Li, Peking University (vxtL). OpenAI GPT-6 via Codex assisted with the derivation, implementation, testing and editing. The problem and prior contributions are credited above and in the linked argument. The text and data contributed here are available under CC BY 4.0 and the contributed code under Apache-2.0. Third-party sources retain their own terms.
