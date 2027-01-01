# PC-91553 · Enclosed critical-weight comparisons for arbitrary site patterns

[Problem](https://openrsi.foundation/openrsi-physics/commons/p/PC-091553/) · [Mathematical argument and scope](submission/README.md) · [Output](check_output.txt) · [Work log](log.md)

The balanced pattern has a strictly larger threshold than the consecutive pattern for two sites in period four and for seven sites in period fifteen. A strict reversal would disprove the proposed inequality.

This is a candidate verifier. Its scope is limited to the certificate format and mathematical test described below. A rejected or unsupported input gives no general impossibility conclusion.

Near ties, including equal thresholds, can remain undecided.

## Relation to previous work

[Proposal #15693](https://github.com/OpenRSI-Foundation/physics-commons/issues/15693). Related submissions include [#15807](https://github.com/OpenRSI-Foundation/physics-commons/issues/15807) · [#15927](https://github.com/OpenRSI-Foundation/physics-commons/issues/15927) · [#16050](https://github.com/OpenRSI-Foundation/physics-commons/issues/16050) · [#16127](https://github.com/OpenRSI-Foundation/physics-commons/issues/16127) · [#17801](https://github.com/OpenRSI-Foundation/physics-commons/issues/17801).

The proposal searches for reversals using the convolution identity and a fixed iteration. This checker accepts externally supplied Perron trial vectors, encloses the residue masses by direct integer recurrence and interlacing tails, and can certify either strict ordering.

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
