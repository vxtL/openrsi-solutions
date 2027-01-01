# PC-90236 · Real orthogonal hierarchy and maximal Pauli algebras

[Problem](https://openrsi.foundation/openrsi-physics/commons/p/PC-090236/) · [Mathematical argument and scope](submission/README.md) · [Output](check_output.txt) · [Work log](log.md)

The Toffoli followed by four Hadamards control reaches level three and admits a commuting image. A negative algebra result with certified membership would disprove the conjecture for this restricted family.

This is a candidate verifier. Its scope is limited to the certificate format and mathematical test described below. A rejected or unsupported input gives no general impossibility conclusion.



## Relation to previous work

[Proposal #2386](https://github.com/OpenRSI-Foundation/physics-commons/issues/2386). Related submissions include [#2476](https://github.com/OpenRSI-Foundation/physics-commons/issues/2476).

The earlier checker in #2386 takes eight image lists and auxiliary flags for an obstruction. This one starts from a full real matrix, recursively checks a supplied level and can return a commuting input family for a positive instance.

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
