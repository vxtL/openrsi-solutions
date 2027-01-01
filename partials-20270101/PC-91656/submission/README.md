# Exact small labelled-path Clifford diameters and signed circuit certificates

Partial solution and verifier for [PC-91656](https://github.com/OpenRSI-Foundation/physics-commons/issues/16481). The general question asks for an upper bound of five times the wire count, with no free permutations or additional wires. The calculation below covers one through four wires. For larger instances the accompanying verifier certifies only the supplied circuit.

## Result

|Wires|Exact maximum CNOT depth|Ordered plane tuples|Double cosets|Output|
|---:|---:|---:|---:|---|
|1|0|1|1|[table](n1.txt)|
|2|3|20|4|[table](n2.txt)|
|3|7|6,720|112|[table](n3.txt)|
|4|9|36,556,800|51,056|[table](n4.txt)|

Wire reversal attains every maximum. In particular, on four wires only 76 of the 36,556,800 ordered plane tuples need nine layers. [The four-wire reversal](r4.json) and [three-wire reversal](r3.json) are explicit circuits. A separate binary-linear search in [reversal.py](reversal.py) gives depths 10 and 8 respectively if only CNOTs are allowed. The comparison uses the same disjoint matching layers in both searches.

The website question follows [Goubault de Brugière et al.](https://arxiv.org/abs/2612.39560). [#17414](https://github.com/OpenRSI-Foundation/physics-commons/issues/17414) already gives upper bounds 9, 13, 19, 22, 28 for two through six wires. Our scope is the exact diameter and its distance distribution through four wires. [#16988](https://github.com/OpenRSI-Foundation/physics-commons/issues/16988) treats typical instances and [#17794](https://github.com/OpenRSI-Foundation/physics-commons/issues/17794) treats families of pivot permutations. The 1 January 2027 search for contributions mentioning 91656 located those three submissions. This search cannot establish priority. The all-size question remains open here.

[Webster, Koutsioumpas and Browne, §3.5 and Table 3](https://arxiv.org/pdf/2503.14660#page=13) already use a depth search over parallel two-qubit symplectic operations. They allow independent input and output permutations, reporting 109 classes and depth 4 for four wires. With fixed labels on a path those permutations are not free. [Shaik and van de Pol](https://arxiv.org/abs/2504.00634) study instance-specific synthesis on coupling graphs.

The earlier [Kliuchnikov and Maslov enumeration](https://arxiv.org/abs/1305.0810) also considers small Clifford circuits, with a different depth metric.

## Reproduction

Use C++17 and Python 3.9+ with standard libraries only. Run in this directory.

    c++ -O3 -std=c++17 diameter.cpp -o .diameter
    for n in 1 2 3 4; do ./.diameter "$n" | diff -u "n$n.txt" -; done
    python3 -B check.py r4.json
    python3 -B check.py r3.json
    python3 -B test.py
    python3 -OB test.py
    python3 -OB midpoint.py

To regenerate the two explicit witnesses from the distance tables, run

    for n in 3 4; do
      PC_EXPORT=1 ./.diameter "$n" > ".dist$n"
      python3 -B extract.py "$n" | diff -u "r$n.json" -
    done

## Why the diameter calculation is exhaustive

Ignore Pauli signs temporarily. Each physical site carries two binary coordinates for its X and Z components, in little-endian site order. A Clifford maps the input pairs of generators to an ordered orthogonal decomposition of the binary symplectic space into nondegenerate planes. Changing an ordered basis in one plane is exactly a free single-site Clifford before the circuit. All six permutations of its three nonzero vectors are available. A plane is stored as its two smallest nonzero vectors, since their XOR gives the remaining vector. The order of the planes is retained.

For two adjacent planes U and V choose any nonzero vectors a in U and b in V and complementary vectors x and y. Right multiplication by local gates followed algebraically by a CNOT allows the new planes

    span(a, x + b),   span(b, y + a).

Here a is the preserved control Z, b the preserved target X. Choosing the other complement merely adds the retained vector, so nine choices suffice. Reversing control and target yields the same set, by local Hadamards. Disjoint edges give independent choices. The recursion in forward either skips the current vertex or uses its next edge and skips both endpoints. It excludes the empty layer. These are precisely the allowed matching layers between arbitrary local gates, with the construction proceeding from the output end toward the input.

Free output Cliffords act on every vector by the same sitewise map. They commute with the right action just described. Consequently the set of reachable next orbits depends only on the current orbit. The identity orbit is fixed. Breadth-first distance in this quotient is exact since each edge can be lifted from any representative and final output rotations are free. There is no quotient by relabelling. The canonical key is the lexicographically least ordered plane tuple over all sitewise permutations. The code first retains maps minimizing the first plane, then minimizes the entire tuple over that fiber.

For an orbit representative, the number of maps yielding its least key equals its stabilizer size. Dividing the full local group size by this count gives the multiplicity reported in each shell. Independently, in dimension 2j the first basis vector has 4^j−1 choices and its symplectic partner has 2^(2j−1) choices. Divide by six ordered bases per plane and continue on the orthogonal complement. The program checks the sum of all multiplicities against this product. Each reached basis comes from actual gates. Conversely all Clifford tableaux give such decompositions. Signs can be prescribed arbitrarily by local Paulis, since pairing with a symplectic basis gives every binary sign pattern. A unitary commuting with every generator is scalar. Thus neither signs nor global phase affect the diameter.

## Individual certificates and tests

The JSON has exactly four keys. Integer n is in 1 through 64. Each nonempty layer in layers is a list of disjoint zero-based [control,target] adjacent pairs. There are at most 5n layers. The locals array holds one row before each layer and one final row. Each row has n strings of up to 20 letters H and S in chronological order. Empty strings are identity. The images array gives signed strings for conjugation by the target in the order X0, Z0, X1, Z1 and so on. Characters run from site zero to the last site. The parser limits input to 1,600,000 bytes and rejects duplicate fields.

[check.py](check.py) represents a Pauli as i^p X^x Z^z. At one site H exchanges the bits and adds twice their product to p. S adds x to p and XORs x into z. CNOT preserves the X-before-Z order, updating the target X bit and control Z bit by XOR. Subtract one phase unit per final Y. The checker requires every resulting sign and letter to match the supplied target exactly. It verifies the stated instance, so an external caller must bind images to the intended problem instance. Rejection carries no impossibility conclusion.

[test.py](test.py) independently counts all 6,720 ordered plane tuples for three wires using entangling Pauli rotations, verifies both reversal circuits on every computational basis state with a common overall factor, and exercises 17 rejection cases. See [recorded tests](tests.txt). The four-wire diameter relies on the exhaustive C++ calculation, with group-size and witness checks. [midpoint.py](midpoint.py) independently proves that reversal needs at least nine layers. It constructs all 479,480 ordered plane tuples within four steps of the identity using the nine Pauli rotations on each selected edge. Reversing the tuple order preserves path adjacency and sends the identity to reversal. The two radius-four balls are disjoint. A path of length at most eight would have a vertex in both balls. This independent check does not use the output quotient or the diameter tables.

OpenAI Codex assisted with selection, derivation, implementation and testing.
