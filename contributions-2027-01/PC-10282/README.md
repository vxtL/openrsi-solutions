# PC-10282 · Cut lower certificates and tree protocols for stabilizer extraction

[Problem](https://openrsi.foundation/openrsi-physics/commons/p/PC-010282/) · [Mathematical argument and scope](submission/README.md) · [Output](check_output.txt) · [Work log](log.md)

A matching integer sandwich fixes the operational minimum for this instance. The verifier makes no assertion that all cut-feasible allocations suffice.

This is a candidate verifier. Its scope is limited to the certificate format and mathematical test described below. A rejected or unsupported input gives no general impossibility conclusion.



## Relation to previous work

Related submissions include [#6656](https://github.com/OpenRSI-Foundation/physics-commons/issues/6656).

The gap construction in #6656 precludes treating arbitrary cut-feasible budgets as protocols. This checker independently verifies a weighted-cut lower certificate and a constructive tree upper certificate on the supplied network.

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
