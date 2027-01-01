# PC-91514 · Exact upper-bound certificates for homogeneous mono-unstable polyhedra

[Problem](https://openrsi.foundation/openrsi-physics/commons/p/PC-091514/) · [Mathematical argument and scope](submission/README.md) · [Output](check_output.txt) · [Work log](log.md)

The verifier reconstructs each entire supporting polygon, triangulates only for the mass integral and checks strict instability against every vertex direction using an exact volume centroid. It handles nonsimplicial facets and zero first derivatives.

This is a candidate verifier. Its scope is limited to the certificate format and mathematical test described below. A rejected or unsupported input gives no general impossibility conclusion.

Reproducing an existing construction does not improve the minimum.

## Relation to previous work

[Proposal #15284](https://github.com/OpenRSI-Foundation/physics-commons/issues/15284). Related submissions include [#16180](https://github.com/OpenRSI-Foundation/physics-commons/issues/16180).

The construction in #16180 concerns lifting a projected example. The checker verifies the final three-dimensional hull directly, including polygonal facets and vertices with a vanishing first derivative.

## Files and reproduction

[check.py](submission/check.py) · [reference.json](submission/reference.json) · [test_local.py](submission/test_local.py)

Tested with Python 3.12. Run from this directory with assertions enabled unless the command explicitly uses optimization. The output file includes the expected exit codes.

```sh
cd submission
python3 -B -m unittest -q
python3 -B -I check.py reference.json
```

Xiaotian Li, Peking University (vxtL). OpenAI GPT-6 via Codex assisted with the derivation, implementation, testing and editing. The problem and prior contributions are credited above and in the linked argument. The text and data contributed here are available under CC BY 4.0 and the contributed code under Apache-2.0. Third-party sources retain their own terms.
