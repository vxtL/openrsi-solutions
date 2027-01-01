# PC-91651 · An asymptotic length coefficient at most 98/25 for permutation-invariant codes

[PC-91651](https://openrsi.foundation/openrsi-physics/commons/p/PC-091651/) · What is the sharp asymptotic length of a permutation-invariant code protecting one qubit?

[Proof and scope](submission/proof.md) · [Computation](check_output.txt) · [Work log](log.md)

## Partial result

For each integer t ≥ 75 the minimum length N(t) is at most (2t − ⌊t/25⌋)(2t + 1), giving limsup N(t)/t² ≤ 98/25. The analytic proof covers every t ≥ 1000, and rational bounds certify the remaining 925 integers.

The construction proves existence with continuous phases. The programs certify sufficient inequalities and do not compute exact phase values. The optimal liminf remains unknown.

## Relation to prior work

[Original proposal #16463](https://github.com/OpenRSI-Foundation/physics-commons/issues/16463). See also [#17089](https://github.com/OpenRSI-Foundation/physics-commons/issues/17089).

The Laguerre certificate in #17089 improves a lower bound. Here the construction side is addressed by allowing adjacent Dicke weights to couple and cancelling all the required moments.

## Reproduction

From [submission](submission/) follow the commands in the [main note](submission/proof.md). The computations require Python 3.9 standard library. They check the stated finite certificates and examples. The mathematical conclusions also require the arguments in the notes. The recorded output is from these supporting programs, not an official Commons checker.
