# PC-91648 · A joint penalty for turns and changes of turning behavior in exponential last passage

[PC-91648](https://openrsi.foundation/openrsi-physics/commons/p/PC-091648/) · Is a corner path the most probable ground state of a directed polymer with exponential site rewards?

[Proof and scope](submission/README.md) · [Computation](check_output.txt) · [Work log](log.md)

## Partial result

Let k count turns and h count changes between successive turn indicators. With B_n = −2n(1 − log 2) + (4/3)√(2n), the winning probability is at most C n^(−13/48) exp(B_n) (149/200)^k (239/250)^h for every square size n ≥ 1 and one absolute constant C.

The proof uses the cited random-matrix estimate from #17538. Its separate long-run bound can be stronger. The corner comparison against all paths with few turns remains open.

## Relation to prior work

[Original proposal #16457](https://github.com/OpenRSI-Foundation/physics-commons/issues/16457). See also [#16739](https://github.com/OpenRSI-Foundation/physics-commons/issues/16739), [#17538](https://github.com/OpenRSI-Foundation/physics-commons/issues/17538), [#17688](https://github.com/OpenRSI-Foundation/physics-commons/issues/17688), [#17791](https://github.com/OpenRSI-Foundation/physics-commons/issues/17791), [#17824](https://github.com/OpenRSI-Foundation/physics-commons/issues/17824).

We use the off-path square and tilt of #16739 and the normalization bound in #17538. The other submissions concern special geometries and finite comparisons. Here a ten-step calculation strengthens the uniform turn penalty and retains a second statistic.

## Reproduction

From [submission](submission/) follow the commands in the [main note](submission/README.md). The computations require Python 3.9 standard library. They check the stated finite certificates and examples. The mathematical conclusions also require the arguments in the notes. The recorded output is from these supporting programs, not an official Commons checker.
