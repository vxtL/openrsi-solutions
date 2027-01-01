# PC-90463 · Exact Knill–Laflamme compression on sparse real encodings

[Problem](https://openrsi.foundation/openrsi-physics/commons/p/PC-090463/) · [Mathematical argument and scope](submission/README.md) · [Output](check_output.txt) · [Work log](log.md)

The control pairs each word of weight one or three with its complement. Its 93 columns are below the known lower bound. The verifier also accepts larger families within its resource limits. No upper bound is claimed.

This is a candidate verifier. Its scope is limited to the certificate format and mathematical test described below. A rejected or unsupported input gives no general impossibility conclusion.



## Relation to previous work

[Proposal #3636](https://github.com/OpenRSI-Foundation/physics-commons/issues/3636). Related submissions include [#4203](https://github.com/OpenRSI-Foundation/physics-commons/issues/4203) · [#12435](https://github.com/OpenRSI-Foundation/physics-commons/issues/12435) · [#16388](https://github.com/OpenRSI-Foundation/physics-commons/issues/16388).

The original checker in #3636 accepts graph-based codes or enumerator data. This one tests a supplied real subspace directly, without a graph representation, a purity assumption or equal column norms.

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
