# PC-14479 · Rational enclosures for the Zhang–Yeung functional

[Problem](https://openrsi.foundation/openrsi-physics/commons/p/PC-014479/) · [Mathematical argument and scope](submission/README.md) · [Output](check_output.txt) · [Work log](log.md)

A strictly negative upper endpoint would disprove the inequality. A positive lower endpoint is instance-specific. The control uses two nonorthogonal product states.

This is a candidate verifier. Its scope is limited to the certificate format and mathematical test described below. A rejected or unsupported input gives no general impossibility conclusion.



## Relation to previous work

Related submissions include [#7509](https://github.com/OpenRSI-Foundation/physics-commons/issues/7509).

The four local ensembles can all contain nonorthogonal rays. This permits finite tests outside the three-classical-register hypothesis of #7509.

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
