# PC-91548 · Strict uphill delay with angular diffusivity growing faster than force

[Problem](https://openrsi.foundation/openrsi-physics/commons/p/PC-091548/) · [Mathematical argument and scope](submission/extension.md) · [Output](check_output.txt) · [Work log](log.md)

Let $f$ denote force and $\nu$ angular diffusivity. A uniform error bound and a quantitative lower bound on the leading coefficient give strict uphill delay for $\nu=o(f^{5/4})$, including $\nu=f^{6/5}$. The proof accounts for the rare exit before taking conditional means.

This is a partial result. The written proof gives the argument. The computations check individual steps and examples.

The comparison at arbitrary fixed parameters and at much faster angular diffusion is open here.

## Relation to previous work

[Proposal #15652](https://github.com/OpenRSI-Foundation/physics-commons/issues/15652). Related submissions include [#15792](https://github.com/OpenRSI-Foundation/physics-commons/issues/15792) · [#15803](https://github.com/OpenRSI-Foundation/physics-commons/issues/15803) · [#15938](https://github.com/OpenRSI-Foundation/physics-commons/issues/15938).

The bounded angular-rate ratio limit is known from #15938. For propulsion in a compact positive interval the new estimate also proves uphill delay when the angular rate divided by the force diverges but the angular rate is of smaller order than the force to the power 5/4.

## Files and reproduction

[check_static.py](submission/check_static.py)

Tested with Python 3.12, NumPy 2.3.5. Run from this directory with assertions enabled unless the command explicitly uses optimization. The output file includes the expected exit codes.

```sh
cd submission
python3 -B check_static.py
```

Xiaotian Li, Peking University (vxtL). OpenAI GPT-6 via Codex assisted with the derivation, implementation, testing and editing. The problem and prior contributions are credited above and in the linked argument. The text and data contributed here are available under CC BY 4.0 and the contributed code under Apache-2.0. Third-party sources retain their own terms.
