# PC-1409 · Labelled three-outcome coincidence violations

[Problem](https://openrsi.foundation/openrsi-physics/commons/p/PC-001409/) · [Mathematical argument and scope](submission/README.md) · [Output](check_output.txt) · [Work log](log.md)

For the example of a rank-two Bell pair and a spectator qutrit, the specified measurements achieve 18/5, strictly above the local bound of 3. This certifies one violation and leaves the universal question open.

This is a candidate verifier. Its scope is limited to the certificate format and mathematical test described below. A rejected or unsupported input gives no general impossibility conclusion.



## Relation to previous work

Related submissions include [#9160](https://github.com/OpenRSI-Foundation/physics-commons/issues/9160).

For a supplied real state and labeled integer basis rows the verifier certifies an explicit violation, including cases outside the maximally mixed marginal regime of #9160. Failure to find a violation gives no upper bound.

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
