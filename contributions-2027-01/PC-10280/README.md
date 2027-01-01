# PC-10280 · W-state violations with lower-order marginals

[Problem](https://openrsi.foundation/openrsi-physics/commons/p/PC-010280/) · [Mathematical argument and scope](submission/README.md) · [Output](check_output.txt) · [Work log](log.md)

The example certifies a score of 3 against a local bound of 2 and hence a visibility upper bound of 2/3. This is a control calculation, below the precision of the existing 16-setting certificate.

This is a candidate verifier. Its scope is limited to the certificate format and mathematical test described below. A rejected or unsupported input gives no general impossibility conclusion.



## Relation to previous work

Related submissions include [#11037](https://github.com/OpenRSI-Foundation/physics-commons/issues/11037).

The verifier checks small user-supplied Bell functionals in the XZ plane, including single-party and two-party terms. The calibration example gives a weaker bound than #11037 and does not replay that larger certificate.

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
