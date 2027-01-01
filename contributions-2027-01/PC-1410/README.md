# PC-1410 · CGLMP lower bounds for a prescribed Schmidt vector

[Problem](https://openrsi.foundation/openrsi-physics/commons/p/PC-001410/) · [Mathematical argument and scope](submission/README.md) · [Output](check_output.txt) · [Work log](log.md)

The supplied bases attain 13/5 on the state whose Schmidt vector is proportional to (1,1,0). The example certifies a lower bound on the optimum, without an optimality claim.

This is a candidate verifier. Its scope is limited to the certificate format and mathematical test described below. A rejected or unsupported input gives no general impossibility conclusion.



## Relation to previous work

Related submissions include [#2988](https://github.com/OpenRSI-Foundation/physics-commons/issues/2988) · [#5183](https://github.com/OpenRSI-Foundation/physics-commons/issues/5183).

The input specifies both the Schmidt amplitudes and the four labeled bases. The checker provides an exact attainable value for the chosen instance, complementing the general bounds in #2988 and the reduction in #5183.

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
