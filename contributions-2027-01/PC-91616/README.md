# PC-91616 · Block shuffle gap equality for arbitrary rates with laminar omitted sets

[Problem](https://openrsi.foundation/openrsi-physics/commons/p/PC-091616/) · [Mathematical argument and scope](submission/proof.md) · [Output](check_output.txt) · [Work log](log.md)

In this class the collective and tagged gaps agree. Decompose functions of unordered label sets into subset harmonics and map their normalized vectors to tensors of centered one-site indicators on smaller universes. The shuffle projections are dominated there by first-factor tagged projections. The orthogonal complement reduces to chains of commuting projections.

This is a partial result. The written proof gives the argument. The computations check individual steps and examples.

The nested example combines shuffles on all pairs of three equal groups with an extra shuffle omitting a nonempty proper subset of the first group. Intersecting omitted sets without containment remain open in general.

## Relation to previous work

[Proposal #15870](https://github.com/OpenRSI-Foundation/physics-commons/issues/15870). Related submissions include [#16081](https://github.com/OpenRSI-Foundation/physics-commons/issues/16081) · [#16228](https://github.com/OpenRSI-Foundation/physics-commons/issues/16228).

Theorem 2 of the [special-cases proof](https://github.com/estirner/caputo-special-cases/blob/301326ac2723a9a46c6c2c117519559ecfbe9e71/PROOF.md) handles pairwise disjoint omitted sets. I extend this to arbitrarily nested laminar families and give a nested example failing both #16081 and #16228.

## Files and reproduction

[test.py](submission/test.py)

Tested with Python 3.12. Run from this directory with assertions enabled unless the command explicitly uses optimization. The output file includes the expected exit codes.

```sh
cd submission
python3 -B test.py
```

Xiaotian Li, Peking University (vxtL). OpenAI GPT-6 via Codex assisted with the derivation, implementation, testing and editing. The problem and prior contributions are credited above and in the linked argument. The text and data contributed here are available under CC BY 4.0 and the contributed code under Apache-2.0. Third-party sources retain their own terms.
