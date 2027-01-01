# PC-90221 · Simultaneous Dicke containment by Clifford phase states

[Problem](https://openrsi.foundation/openrsi-physics/commons/p/PC-090221/) · [Mathematical argument and scope](submission/README.md) · [Output](check_output.txt) · [Work log](log.md)

The sample gives six stabilizer rays spanning the six-dimensional symmetric subspace for n=5. This finite equality yields no record for the asymptotic exponent.

This is a candidate verifier. Its scope is limited to the certificate format and mathematical test described below. A rejected or unsupported input gives no general impossibility conclusion.



## Relation to previous work

[Proposal #2000](https://github.com/OpenRSI-Foundation/physics-commons/issues/2000). Related submissions include [#2337](https://github.com/OpenRSI-Foundation/physics-commons/issues/2337) · [#8307](https://github.com/OpenRSI-Foundation/physics-commons/issues/8307).

The test concerns a single finite family of stabilizer states. It checks containment of every Dicke vector in the same span, complementary to the asymptotic upper bound in #2337.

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
