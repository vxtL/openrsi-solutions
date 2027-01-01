# PC-91329 · Exact certificates for ambiguous regions in three-qubit tomography

[Problem](https://openrsi.foundation/openrsi-physics/commons/p/PC-091329/) · [Mathematical argument and scope](submission/README.md) · [Output](check_output.txt) · [Work log](log.md)

The exact checker certifies 16 distinct continuous families of orthogonal pure-state pairs for each design in an explicit 54-coordinate box. Each family is parametrized by an interval, and every pair gives identical probabilities in all six settings. At the integer center, all 45 squared cosines of same-site angles are distinct. All 90 ordered four-degree tests of #14079 are inconclusive there, as confirmed by separate integer arithmetic.

This is a candidate verifier. Its scope is limited to the certificate format and mathematical test described below. A rejected or unsupported input gives no general impossibility conclusion.

This certifies a sufficient obstruction in specific regions. Neither failure of the verifier nor a zero degree sum implies successful tomography. The unrestricted six-setting question remains open.

## Relation to previous work

[The proposal #12249](https://github.com/OpenRSI-Foundation/physics-commons/issues/12249) supplies an ambiguity check for an individual rational witness. [#13426](https://github.com/OpenRSI-Foundation/physics-commons/issues/13426) gives the GHZ obstruction. [#13609](https://github.com/OpenRSI-Foundation/physics-commons/issues/13609) treats cyclic triples and robust failure, and [#14079](https://github.com/OpenRSI-Foundation/physics-commons/issues/14079) gives a four-degree obstruction. The new certificate uses a contraction test, with explicit coordinate tolerances and no symmetry requirement.

The box certificate works for independently perturbed axes with no orbit assumption. At its center, all 90 four-degree tests in the comparison with #14079 are inconclusive, yet the contraction test certifies 16 disjoint families.

## Files and reproduction

[PROOF.md](submission/PROOF.md) · [compare.py](submission/compare.py) · [example.json](submission/example.json) · [log.md](submission/log.md) · [test_verify.py](submission/test_verify.py) · [verify.py](submission/verify.py)

Tested with Python 3.12. Run from this directory with assertions enabled unless the command explicitly uses optimization. The output file includes the expected exit codes.

```sh
cd submission
python3 -B -m unittest -q
python3 -B -I verify.py example.json
python3 -B -I compare.py
```

Xiaotian Li, Peking University (vxtL). OpenAI GPT-6 via Codex assisted with the derivation, implementation, testing and editing. The problem and prior contributions are credited above and in the linked argument. The text and data contributed here are available under CC BY 4.0 and the contributed code under Apache-2.0. Third-party sources retain their own terms.
