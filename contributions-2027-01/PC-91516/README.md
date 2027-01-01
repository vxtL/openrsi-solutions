# PC-91516 · Exact circuit masses in the full-density cubic mirror model

[Problem](https://openrsi.foundation/openrsi-physics/commons/p/PC-091516/) · [Mathematical argument and scope](submission/README.md) · [Output](check_output.txt) · [Work log](log.md)

Closing circuits through length twelve gives an escape-probability upper bound of 722128387/732421875.

This is a candidate verifier. Its scope is limited to the certificate format and mathematical test described below. A rejected or unsupported input gives no general impossibility conclusion.

Finite closure counts cannot establish that the infinite-trail probability is positive.

## Relation to previous work

[Proposal #15274](https://github.com/OpenRSI-Foundation/physics-commons/issues/15274). Related submissions include [#16092](https://github.com/OpenRSI-Foundation/physics-commons/issues/16092) · [#16568](https://github.com/OpenRSI-Foundation/physics-commons/issues/16568).

The earlier estimates in #16092 and #16568 concern lower bounds on escape to a finite radius. Here exact short-circuit probabilities give an upper bound on escape to infinity, including revisits with partially exposed matchings.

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
