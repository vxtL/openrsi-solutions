# PC-91673 · An obstruction for 42 commensurate phase rays and a degree condition for algebraic designs

[PC-91673](https://openrsi.foundation/openrsi-physics/commons/p/PC-091673/) · Can 43 equal-amplitude states in dimension seven reproduce the second moment of random phases?

[Proof and scope](submission/README.md) · [Computation](check_output.txt) · [Work log](log.md)

[Proof for roots of unity](submission/cyclotomic.md) · [Coefficient fields and modular screening](submission/field.md)

## Partial result

Among seven-dimensional flat rays with pairwise squared overlaps 6/49, no 42 can be simultaneously dephased to roots of unity. For an algebraic 43-ray solution, any common real number field containing the real and imaginary parts must contain √43, have degree divisible by four and have even residue degrees at every prime above 3.

The unrestricted question is unresolved. The exact witness verifier has positive controls in smaller dimensions and a seven-dimensional 48-row example only. Failure of the truncated example excludes that candidate alone.

## Relation to prior work

[Original proposal #17837](https://github.com/OpenRSI-Foundation/physics-commons/issues/17837).

No earlier solution was located on the problem page or in the issue search. The proposal describes the subgroup exclusion. The obstruction here does not require closure under multiplication.

## Reproduction

From [submission](submission/) follow the commands in the [main note](submission/README.md). The computations require Python 3.9 standard library. They check the stated finite certificates and examples. The mathematical conclusions also require the arguments in the notes. The recorded output is from these supporting programs, not an official Commons checker.
