# PC-6977 · Classical facet rank and a GHZ separation test

[Problem](https://openrsi.foundation/openrsi-physics/commons/p/PC-006977/) · [Mathematical argument and scope](submission/README.md) · [Output](check_output.txt) · [Work log](log.md)

The example has classical score 2 and a maximizing face of dimension 7 in dimension 8. The given GHZ strategy attains 4. This rules out a common optimal facet for this instance only.

This is a candidate verifier. Its scope is limited to the certificate format and mathematical test described below. A rejected or unsupported input gives no general impossibility conclusion.



## Relation to previous work

Related submissions include [#7751](https://github.com/OpenRSI-Foundation/physics-commons/issues/7751).

For each submitted XOR functional the checker returns the affine dimension of its classical maximizing face and tests an explicit GHZ strategy. The format includes four-party games beyond the three-party setting in #7751.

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
