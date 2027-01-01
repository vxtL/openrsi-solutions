# PC-90452 · Codeword-stabilized subspaces against all 4,983 Pauli errors

[Problem](https://openrsi.foundation/openrsi-physics/commons/p/PC-090452/) · [Mathematical argument and scope](submission/README.md) · [Output](check_output.txt) · [Work log](log.md)

The sample is a ten-site induced graph from the twelve-cycle with extra cyclic distances three and six, plus one isolated vertex. Its labels span the two removed neighborhoods. The check is direct. This gives no unrestricted upper bound.

This is a candidate verifier. Its scope is limited to the certificate format and mathematical test described below. A rejected or unsupported input gives no general impossibility conclusion.



## Relation to previous work

[Proposal #3585](https://github.com/OpenRSI-Foundation/physics-commons/issues/3585). Related submissions include [#4700](https://github.com/OpenRSI-Foundation/physics-commons/issues/4700) · [#4706](https://github.com/OpenRSI-Foundation/physics-commons/issues/4706) · [#13117](https://github.com/OpenRSI-Foundation/physics-commons/issues/13117).

The checker in #3585 has stabilizer, numerical isometry and enumerator modes. Here a graph and a possibly nonlinear list of word labels give an exact integer test of the individual Pauli compressions, including degenerate errors.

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
