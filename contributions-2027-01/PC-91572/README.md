# PC-91572 · Honeycomb entropy intervals from two rooted deletion trees

[Problem](https://openrsi.foundation/openrsi-physics/commons/p/PC-091572/) · [Mathematical argument and scope](submission/README.md) · [Output](check_output.txt) · [Work log](log.md)

At depth 26 the example certifies the interval [0.58170036588, 0.58170036723] in natural units per vertex.

This is a candidate verifier. Its scope is limited to the certificate format and mathematical test described below. A rejected or unsupported input gives no general impossibility conclusion.

The requested analytic evaluation remains open in this calculation. No precision record is claimed.

## Relation to previous work

[Proposal #15738](https://github.com/OpenRSI-Foundation/physics-commons/issues/15738). Related submissions include [#15854](https://github.com/OpenRSI-Foundation/physics-commons/issues/15854) · [#15861](https://github.com/OpenRSI-Foundation/physics-commons/issues/15861) · [#17860](https://github.com/OpenRSI-Foundation/physics-commons/issues/17860).

The checker bounds the thermodynamic limit directly by local matching recursions with outward rounding. It supplies an independent numerical test of the expansions in #15854, #15861 and #17860, without evaluating their coefficients.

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
