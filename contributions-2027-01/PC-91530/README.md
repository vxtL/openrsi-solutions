# PC-91530 · A periodic-sink checker for the classical Hénon map

[Problem](https://openrsi.foundation/openrsi-physics/commons/p/PC-091530/) · [Mathematical argument and scope](submission/README.md) · [Output](check_output.txt) · [Work log](log.md)

A balanced product tree tracks affine forcing and its adjugate correction separately. In a linear number of constant-size block operations the checker certifies all closure coordinates, containment and strict Jury stability using integer intervals. Precision affects the cost of each operation.

This is a candidate verifier. Its scope is limited to the certificate format and mathematical test described below. A rejected or unsupported input gives no general impossibility conclusion.

This is a one-sided verifier. Diagnostic cases use distinct parameters and cannot set a verdict. No sink or period exclusion at the classical parameters is claimed.

## Relation to previous work

My [proposal #15303](https://github.com/OpenRSI-Foundation/physics-commons/issues/15303) gives the trace criterion and a short-period exclusion exercise. The proposed checker tests a supplied orbit, using a cyclic inverse action and a nonlinear self-map test. See also [#16028](https://github.com/OpenRSI-Foundation/physics-commons/issues/16028).

The localization in #16028 restricts where to search for sinks. This checker takes a proposed cyclic word and tests closure, trapping and strict stability at the classical parameters. The positive controls use different parameters.

## Files and reproduction

[PROOF.md](submission/PROOF.md) · [candidates.py](submission/candidates.py) · [log.md](submission/log.md) · [replay.py](submission/replay.py) · [test_verify.py](submission/test_verify.py) · [verify.py](submission/verify.py)

Tested with Python 3.12. Run from this directory with assertions enabled unless the command explicitly uses optimization. The output file includes the expected exit codes.

```sh
cd submission
python3 -B -m unittest -q
python3 -B replay.py
```

Xiaotian Li, Peking University (vxtL). OpenAI GPT-6 via Codex assisted with the derivation, implementation, testing and editing. The problem and prior contributions are credited above and in the linked argument. The text and data contributed here are available under CC BY 4.0 and the contributed code under Apache-2.0. Third-party sources retain their own terms.
