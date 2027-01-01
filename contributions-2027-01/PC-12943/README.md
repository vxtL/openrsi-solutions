# PC-12943 · Low-rank Gram certificates for six-dimensional contacts

[Problem](https://openrsi.foundation/openrsi-physics/commons/p/PC-012943/) · [Mathematical argument and scope](submission/README.md) · [Output](check_output.txt) · [Work log](log.md)

The sample Gram matrix has rank six and certifies 72 contacts. It uses 40 vectors with two nonzero coordinates ±2 and 32 sign vectors with a sixth coordinate equal to √3 times their sign product. All squared norms are eight.

This is a candidate verifier. Its scope is limited to the certificate format and mathematical test described below. A rejected or unsupported input gives no general impossibility conclusion.



## Relation to previous work

Related submissions include [#10839](https://github.com/OpenRSI-Foundation/physics-commons/issues/10839) · [#16921](https://github.com/OpenRSI-Foundation/physics-commons/issues/16921).

The verifier accepts rational Gram matrices without requiring coordinates, a lattice assumption or proximity to E6 as in #10839. The 72-point control is a normalization check. A larger verified code would improve the lower bound.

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
