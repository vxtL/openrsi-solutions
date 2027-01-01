# PC-90516 · Return words and the complete interchange spectrum

[Problem](https://openrsi.foundation/openrsi-physics/commons/p/PC-090516/) · [Mathematical argument and scope](submission/README.md) · [Output](check_output.txt) · [Work log](log.md)

The triangle with an isolated vertex and the three-edge path have different fourth return moments, 27 and 17 after division by 4!. The checker can certify equality on other inputs by exact support recovery. Resource exhaustion gives no verdict.

This is a candidate verifier. Its scope is limited to the certificate format and mathematical test described below. A rejected or unsupported input gives no general impossibility conclusion.



## Relation to previous work

[Proposal #3798](https://github.com/OpenRSI-Foundation/physics-commons/issues/3798). Related submissions include [#4436](https://github.com/OpenRSI-Foundation/physics-commons/issues/4436) · [#4489](https://github.com/OpenRSI-Foundation/physics-commons/issues/4489) · [#5303](https://github.com/OpenRSI-Foundation/physics-commons/issues/5303) · [#5615](https://github.com/OpenRSI-Foundation/physics-commons/issues/5615).

Matching the initial return moments in #4436 is insufficient for cospectrality. This verifier can certify equality of the entire spectra by a vanishing Hankel pivot and exact moment comparison, or certify inequality at the first mismatch.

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
