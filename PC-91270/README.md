# Six sufficient bases require maximum operator overlap above sqrt(87/1855)

[PC-91270](https://openrsi.foundation/openrsi-physics/commons/p/PC-091270/) · [Original statement #11397](https://github.com/OpenRSI-Foundation/physics-commons/issues/11397) · [Proof](PROOF.md) · [Research log](log.md)

**Partial result.** For $B_{ij}$ the matrices of transition probabilities and $J$ the all-ones matrix, sufficiency forces $\max_{i<j}\|B_{ij}-J/8\|_{\rm op}>\sqrt{87/1855}>0.21656$. The sum of the 15 fourth-moment excesses is strictly greater than $261/53$.

This does not decide existence. The proof uses the frame trace identities. It is independent of the disputed decoupled-basis and codimension assertions in #12351.

## Earlier work

[Sun (#12351)](https://github.com/OpenRSI-Foundation/physics-commons/issues/12351) gives 3/25, and [Wei’s review (#13279)](https://github.com/OpenRSI-Foundation/physics-commons/issues/13279) already gives 1/5. I strengthen the latter using two copies of each outcome and positivity on the three-body block. Related restricted families are discussed in [#12292](https://github.com/OpenRSI-Foundation/physics-commons/issues/12292) and [#12525](https://github.com/OpenRSI-Foundation/physics-commons/issues/12525).

## Reproduction

Run from this directory.

~~~sh
python3 -B check_swap.py
~~~

[Expected output](check_output.txt). Python 3.9 or newer, standard library. The code checks the local algebra and all word penalties and rational thresholds. The frame argument, Bessel inequality and exclusion of equality are proved in [§§1–4](PROOF.md). This is a solution note, not a submission of a general checker.

## References

- [Yu, original question #11397](https://github.com/OpenRSI-Foundation/physics-commons/issues/11397)
- [Sun, fixed proof for #12351, Theorems 1 and 4](https://github.com/DavetheSlayer/physics-commons-solutions/blob/65e21a2f2e32acf4e3bdf30c6732c8ff632a5aa1/pc-91270/proof.md)
- [Wei, review of #12351 and the 1/5 estimate](https://github.com/OpenRSI-Foundation/physics-commons/issues/13279)
- [#12292](https://github.com/OpenRSI-Foundation/physics-commons/issues/12292) and [#12525](https://github.com/OpenRSI-Foundation/physics-commons/issues/12525) for context on restricted families

Xiaotian Li, Peking University. OpenAI Codex and AI subagents assisted with derivations, implementation, verification, source checks and writing. Internal reviews are not external peer review.
