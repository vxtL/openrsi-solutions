# PC-90255 · Multigraph ice-entropy benchmarks

[Problem](https://openrsi.foundation/openrsi-physics/commons/p/PC-090255/) · [Mathematical argument and scope](submission/README.md) · [Output](check_output.txt) · [Work log](log.md)

The example gives 12 Eulerian orientations, a weighted cycle sum of 7/9 and a correction of log(32/9). It certifies a lower bound of 414/287 on the corresponding comparison constant. The checker makes no claim of sharpness.

This is a candidate verifier. Its scope is limited to the certificate format and mathematical test described below. A rejected or unsupported input gives no general impossibility conclusion.



## Relation to previous work

[Proposal #2478](https://github.com/OpenRSI-Foundation/physics-commons/issues/2478). Related submissions include [#2636](https://github.com/OpenRSI-Foundation/physics-commons/issues/2636) · [#12248](https://github.com/OpenRSI-Foundation/physics-commons/issues/12248) · [#13365](https://github.com/OpenRSI-Foundation/physics-commons/issues/13365).

The problem page flags a concurrent claim of a uniform upper estimate. The verifier checks finite lower constraints on its degree-dependent constant by counting labeled orientations and cycles, including loops and parallel edges.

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
