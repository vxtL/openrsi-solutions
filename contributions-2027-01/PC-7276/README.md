# PC-7276 · Exact facet and relabeling exclusion certificates

[Problem](https://openrsi.foundation/openrsi-physics/commons/p/PC-007276/) · [Mathematical argument and scope](submission/README.md) · [Output](check_output.txt) · [Work log](log.md)

The lifted CHSH inequality has support value 2 and 512 tight assignments with affine dimension 33. Its invariant differs from that of the supplied positivity facet. The comparison excludes one orbit only.

This is a candidate verifier. Its scope is limited to the certificate format and mathematical test described below. A rejected or unsupported input gives no general impossibility conclusion.



## Relation to previous work

Related submissions include [#11084](https://github.com/OpenRSI-Foundation/physics-commons/issues/11084) · [#16910](https://github.com/OpenRSI-Foundation/physics-commons/issues/16910).

The rank test includes all ten marginal coordinates as well as the 24 correlations. It can check candidates outside the full-correlation sector in #11084. An invariant mismatch rules out only the supplied comparisons.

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
