# PC-91359 · Bell witnesses optimized over the full CHSH disk

[Problem](https://openrsi.foundation/openrsi-physics/commons/p/PC-091359/) · [Mathematical argument and scope](submission/README.md) · [Output](check_output.txt) · [Work log](log.md)

The two-setting control has squared ratio exactly one at highly unequal coefficients.

This is a candidate verifier. Its scope is limited to the certificate format and mathematical test described below. A rejected or unsupported input gives no general impossibility conclusion.

Only a squared ratio strictly above one disproves locality. Equality leaves the general question open.

## Relation to previous work

[Proposal #13201](https://github.com/OpenRSI-Foundation/physics-commons/issues/13201). Related submissions include [#14638](https://github.com/OpenRSI-Foundation/physics-commons/issues/14638) · [#14888](https://github.com/OpenRSI-Foundation/physics-commons/issues/14888) · [#14906](https://github.com/OpenRSI-Foundation/physics-commons/issues/14906) · [#16065](https://github.com/OpenRSI-Foundation/physics-commons/issues/16065) · [#16591](https://github.com/OpenRSI-Foundation/physics-commons/issues/16591).

The checker optimizes both state coefficients over the full disk for each submitted Bell functional and rational pair of measurement lists. Lists can exceed four settings on both sides, so the search extends beyond #14906. Only a strict separation is a counterexample.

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
