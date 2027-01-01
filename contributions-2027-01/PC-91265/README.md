# PC-91265 · Exact grid protocols for the remote CNOT

[Problem](https://openrsi.foundation/openrsi-physics/commons/p/PC-091265/) · [Mathematical argument and scope](submission/README.md) · [Output](check_output.txt) · [Work log](log.md)

Cyclotomic integer arithmetic checks a supplied protocol against the complete eight-dimensional target up to one common scalar. A separate integer test enforces the strict runtime bound.

This is a candidate verifier. Its scope is limited to the certificate format and mathematical test described below. A rejected or unsupported input gives no general impossibility conclusion.

No faster gate is supplied. Excluding these protocols could not establish a continuous-control lower bound.

## Relation to previous work

[Proposal #11316](https://github.com/OpenRSI-Foundation/physics-commons/issues/11316). Related submissions include [#12291](https://github.com/OpenRSI-Foundation/physics-commons/issues/12291) · [#13048](https://github.com/OpenRSI-Foundation/physics-commons/issues/13048) · [#13774](https://github.com/OpenRSI-Foundation/physics-commons/issues/13774).

The supplied protocol can have many changes of the endpoint axes. On the supported grids the verifier checks the full remote gate up to a common phase and the strict time inequality independently.

## Files and reproduction

[check.py](submission/check.py) · [test_local.py](submission/test_local.py)

Tested with Python 3.12. Run from this directory with assertions enabled unless the command explicitly uses optimization. The output file includes the expected exit codes.

```sh
cd submission
python3 -B -m unittest -q
python3 -B -I check.py control.json  # expected rejection, exit 1
```

Xiaotian Li, Peking University (vxtL). OpenAI GPT-6 via Codex assisted with the derivation, implementation, testing and editing. The problem and prior contributions are credited above and in the linked argument. The text and data contributed here are available under CC BY 4.0 and the contributed code under Apache-2.0. Third-party sources retain their own terms.
