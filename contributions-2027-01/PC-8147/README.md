# PC-8147 · Twist-resolved exact box enumeration

[Problem](https://openrsi.foundation/openrsi-physics/commons/p/PC-008147/) · [Mathematical argument and scope](submission/README.md) · [Output](check_output.txt) · [Work log](log.md)

Of the 229 tilings of the 3 by 3 by 2 box, 227 have twist zero and one each has twist +1 and −1. This finite reference uses exponential enumeration and gives no polynomial complexity bound.

This is a candidate verifier. Its scope is limited to the certificate format and mathematical test described below. A rejected or unsupported input gives no general impossibility conclusion.



## Relation to previous work

Related submissions include [#13073](https://github.com/OpenRSI-Foundation/physics-commons/issues/13073) · [#14744](https://github.com/OpenRSI-Foundation/physics-commons/issues/14744) · [#17547](https://github.com/OpenRSI-Foundation/physics-commons/issues/17547).

For boxes of even volume at most 28 the checker recomputes every signed twist count by direct enumeration. This gives a reference for testing the modular counts and signed moments of #14744 and #17547 on small inputs, with no claim of polynomial complexity.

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
