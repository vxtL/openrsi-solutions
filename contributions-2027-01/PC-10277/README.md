# PC-10277 · Rational projective witnesses for XXZ states

[Problem](https://openrsi.foundation/openrsi-physics/commons/p/PC-010277/) · [Mathematical argument and scope](submission/README.md) · [Output](check_output.txt) · [Work log](log.md)

On the singlet control, the verifier certifies a score of 14/5 against a local bound of 2. This checks a specific nonlocality witness. Absence of a witness would leave locality undecided.

This is a candidate verifier. Its scope is limited to the certificate format and mathematical test described below. A rejected or unsupported input gives no general impossibility conclusion.



## Relation to previous work

Related submissions include [#8887](https://github.com/OpenRSI-Foundation/physics-commons/issues/8887) · [#14547](https://github.com/OpenRSI-Foundation/physics-commons/issues/14547).

The checker verifies a submitted finite projective witness at a fixed physical point and separately reports whether any CHSH violation is possible there. It does not infer locality from unsuccessful tests or claim a new Werner threshold.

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
