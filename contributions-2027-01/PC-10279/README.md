# PC-10279 · Exact equatorial GHZ visibility witnesses

[Problem](https://openrsi.foundation/openrsi-physics/commons/p/PC-010279/) · [Mathematical argument and scope](submission/README.md) · [Output](check_output.txt) · [Work log](log.md)

For the Mermin control the local score is 2 and the pure-state score is 4, giving an upper bound of 1/2 on the visibility threshold. This calibration does not improve the published bound.

This is a candidate verifier. Its scope is limited to the certificate format and mathematical test described below. A rejected or unsupported input gives no general impossibility conclusion.



## Relation to previous work

Related submissions include [#10815](https://github.com/OpenRSI-Foundation/physics-commons/issues/10815) · [#10986](https://github.com/OpenRSI-Foundation/physics-commons/issues/10986).

The verifier checks upper bounds obtained from submitted equatorial full-correlation inequalities by optimizing the last party exactly. This complements the lower-bound construction in #10986. The Mermin example is a control.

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
