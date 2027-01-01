# PC-4248 · Exact separation by QAOA spectral moments

[Problem](https://openrsi.foundation/openrsi-physics/commons/p/PC-004248/) · [Mathematical argument and scope](submission/README.md) · [Output](check_output.txt) · [Work log](log.md)

For the two regular six-vertex graphs the certificate exhibits a single separating choice of angles. Matching at a finite list of angles cannot prove universal indistinguishability.

This is a candidate verifier. Its scope is limited to the certificate format and mathematical test described below. A rejected or unsupported input gives no general impossibility conclusion.



## Relation to previous work

Related submissions include [#9233](https://github.com/OpenRSI-Foundation/physics-commons/issues/9233).

This is a certificate of separation at supplied circuit angles. It can distinguish individual pairs with the same degree histogram, beyond a comparison of the degree data in #9233.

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
