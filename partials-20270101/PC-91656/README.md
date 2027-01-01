# PC-91656 · Exact worst-case CNOT depths 7 and 9 on labelled three- and four-wire Clifford paths

[PC-91656](https://openrsi.foundation/openrsi-physics/commons/p/PC-091656/) · Can every Clifford operation on a line be implemented in CNOT depth at most 5n with fixed output locations?

[Proof and scope](submission/README.md) · [Computation](check_output.txt) · [Work log](log.md)

## Partial result

For one through four wires the maximum of the minimum CNOT depth is 0, 3, 7 and 9, respectively. Reversal attains each maximum. A separate radius-four search gives disjoint balls for the identity and four-wire reversal.

The general 5n question remains open here. The four-wire upper bound uses exhaustive computation. The signed circuit verifier checks individual witnesses only.

## Relation to prior work

[Original proposal #16481](https://github.com/OpenRSI-Foundation/physics-commons/issues/16481). See also [#17414](https://github.com/OpenRSI-Foundation/physics-commons/issues/17414), [#16988](https://github.com/OpenRSI-Foundation/physics-commons/issues/16988), [#17794](https://github.com/OpenRSI-Foundation/physics-commons/issues/17794).

Prior work establishes upper bounds through six wires, a typical-instance result and structured families. The new calculation gives exact diameters and distance distributions through four wires.

## Reproduction

From [submission](submission/) follow the commands in the [main note](submission/README.md). The computations require Python 3.9 standard library and a C++17 compiler. They check the stated finite certificates and examples. The mathematical conclusions also require the arguments in the notes. The recorded output is from these supporting programs, not an official Commons checker.
