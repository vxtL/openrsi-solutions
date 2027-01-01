# PC-91480 · Strict ordering of the first-scattering threshold throughout the Henyey–Greenstein family

[Problem](https://openrsi.foundation/openrsi-physics/commons/p/PC-091480/) · [Mathematical argument and scope](submission/proof.md) · [Output](check_output.txt) · [Work log](log.md)

A half-space kernel split gives a uniform positive anisotropy derivative for the normalized first variation on the full interval from zero to one. Combined with the earlier simple-crossing theorem it makes the threshold strictly increasing. A smaller positive bound holds in an explicit thin slab of scattering parameters.

This is a partial result. The written proof gives the argument. The computations check individual steps and examples.

Unimodality at general positive scattering depth remains open.

## Relation to previous work

[Proposal #14372](https://github.com/OpenRSI-Foundation/physics-commons/issues/14372). Related submissions include [#15380](https://github.com/OpenRSI-Foundation/physics-commons/issues/15380) · [#15527](https://github.com/OpenRSI-Foundation/physics-commons/issues/15527) · [#16691](https://github.com/OpenRSI-Foundation/physics-commons/issues/16691).

The crossing theorem of #15527 gives monotonicity near the two endpoints. I prove strict monotonicity across the entire interval and an explicit positive-depth estimate, leaving the global stationary-point count outside the regime of #15380 open.

## Files and reproduction

[checks.md](submission/checks.md) · [verify.py](submission/verify.py)

Tested with Python 3.12, python-flint 0.9.0. Run from this directory with assertions enabled unless the command explicitly uses optimization. The output file includes the expected exit codes.

```sh
cd submission
python3 -B verify.py
```

Xiaotian Li, Peking University (vxtL). OpenAI GPT-6 via Codex assisted with the derivation, implementation, testing and editing. The problem and prior contributions are credited above and in the linked argument. The text and data contributed here are available under CC BY 4.0 and the contributed code under Apache-2.0. Third-party sources retain their own terms.
