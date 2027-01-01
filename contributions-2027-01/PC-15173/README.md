# PC-15173 · Independent-set occupation and extremal ratios

[Problem](https://openrsi.foundation/openrsi-physics/commons/p/PC-015173/) · [Mathematical argument and scope](submission/README.md) · [Output](check_output.txt) · [Work log](log.md)

For the Petersen graph the checker obtains an independence number of 4 and a mean occupancy of 45/19. Hence any uniform gap parameter is at most 31/45. Finite tests alone cannot prove a positive uniform gap.

This is a candidate verifier. Its scope is limited to the certificate format and mathematical test described below. A rejected or unsupported input gives no general impossibility conclusion.



## Relation to previous work

Related submissions include [#4710](https://github.com/OpenRSI-Foundation/physics-commons/issues/4710).

The verifier checks the finite seed ratio in #4710 from an arbitrary submitted triangle-free graph of up to 32 vertices. The independent-set polynomial also gives a rational ceiling on the proposed universal gap.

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
