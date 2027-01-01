# PC-7724 · Strict Schmidt-rank-two partial-transpose witnesses

[Problem](https://openrsi.foundation/openrsi-physics/commons/p/PC-007724/) · [Mathematical argument and scope](submission/README.md) · [Output](check_output.txt) · [Work log](log.md)

An alternating numerical search suggested the integer control. Replaying it needs no numerical optimizer. At D=3, p=4/7 and two copies the negative sign confirms distillability at the known endpoint. It gives no answer in an entire neighborhood of 1/2.

This is a candidate verifier. Its scope is limited to the certificate format and mathematical test described below. A rejected or unsupported input gives no general impossibility conclusion.



## Relation to previous work

Related submissions include [#9400](https://github.com/OpenRSI-Foundation/physics-commons/issues/9400).

The checker evaluates supplied real Schmidt-rank-two witnesses at fixed parameters. The exclusion window in #9400 is a lower bound on the location of any positive test, not the criterion used here.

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
