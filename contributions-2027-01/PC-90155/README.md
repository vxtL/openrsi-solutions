# PC-90155 · Distance certificates for sparse non-CSS stabilizer codes

[Problem](https://openrsi.foundation/openrsi-physics/commons/p/PC-090155/) · [Mathematical argument and scope](submission/README.md) · [Output](check_output.txt) · [Work log](log.md)

The five-qubit perfect code is a regression case. Its squared ratio gives a lower constraint on the square of any absolute constant. A bounded search gives no asymptotic conclusion.

This is a candidate verifier. Its scope is limited to the certificate format and mathematical test described below. A rejected or unsupported input gives no general impossibility conclusion.



## Relation to previous work

[Proposal #1806](https://github.com/OpenRSI-Foundation/physics-commons/issues/1806). Related submissions include [#2425](https://github.com/OpenRSI-Foundation/physics-commons/issues/2425) · [#6258](https://github.com/OpenRSI-Foundation/physics-commons/issues/6258) · [#11042](https://github.com/OpenRSI-Foundation/physics-commons/issues/11042) · [#12131](https://github.com/OpenRSI-Foundation/physics-commons/issues/12131) · [#12160](https://github.com/OpenRSI-Foundation/physics-commons/issues/12160) · [#12175](https://github.com/OpenRSI-Foundation/physics-commons/issues/12175) · [#12259](https://github.com/OpenRSI-Foundation/physics-commons/issues/12259) · [#12410](https://github.com/OpenRSI-Foundation/physics-commons/issues/12410) · [#12726](https://github.com/OpenRSI-Foundation/physics-commons/issues/12726) · [#12989](https://github.com/OpenRSI-Foundation/physics-commons/issues/12989).

This finite check takes arbitrary commuting generators of weight at most four. It verifies the minimum logical weight without first requiring the CSS or overlap hypotheses of #12259 or #12410.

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
