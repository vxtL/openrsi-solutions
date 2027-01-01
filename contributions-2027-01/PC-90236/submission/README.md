# PC-90236 · Real orthogonal hierarchy and maximal Pauli algebras

[Physics Commons PC-90236](https://openrsi.foundation/openrsi-physics/commons/p/PC-090236/) · Is every four-qubit gate in the finite Clifford hierarchy generalized semi-Clifford?

For a real four-qubit gate with an integral representative, certify membership at a supplied hierarchy level and decide the generalized semi-Clifford condition.

Supply a real integer matrix and a level k. Require mutually orthogonal rows of identical positive norm. Scale factors cancel in every test, so divide out the gcd at each step and choose one global sign. Level one requires a translation of the computational labels with a Boolean linear sign up to this normalization. At level two the eight single-qubit generators suffice since the Pauli target is closed under multiplication. Above that, conjugate every XZ word and recurse. Budget exhaustion rejects the certificate.

The Walsh transform of each displacement diagonal gives exactly the Pauli support. The image of a maximal commuting algebra lies in such an algebra precisely when the union of these supports is pairwise commuting. Necessity follows from uniqueness of Pauli expansion. Sufficiency follows by extending an isotropic subspace and equality of the two algebra dimensions. Enumerate commuting subspaces by adjoining independent generators and closing under XOR. If the support test fails for a subspace it also fails for every extension.

The Toffoli followed by four Hadamards control reaches level three and admits a commuting image. A negative algebra result with certified membership would disprove the conjecture for this restricted family.

## Replay and certification boundary

Run `python3 -B check.py example.json` and `python3 -B test.py` with Python 3.9 or newer. Only the standard library is required. The JSON object has exactly three keys. The integer `pc` selects this problem, `input` contains the integer arrays described above, and `claim` must match every recomputed output field. Exact fractions in strings use lowest terms. Indexing starts at zero unless stated otherwise.

The file limit is 1.5 MB. Input integers have magnitude at most 10^12. Use process limits for untrusted input. Exhaustion, missing data or a nonzero exit confers no verdict. Only the displayed conclusion about this certificate is checked.

```json
{"level_at_most": 3, "generalized": true, "input_family": [0, 1, 4, 5, 8, 9, 12, 13, 32, 33, 36, 37, 40, 41, 44, 45]}
```

Earlier work is linked for comparison. Its proofs are not part of the certificate.

[#2476](https://github.com/OpenRSI-Foundation/physics-commons/issues/2476)

## Coverage and comparison

The earlier checker in [#2386](https://github.com/OpenRSI-Foundation/physics-commons/issues/2386) takes eight image lists and auxiliary flags for an obstruction. This one starts from a full real matrix, recursively checks a supplied level and can return a commuting input family for a positive instance. Compare the [earlier script](https://github.com/DelicateNorman/pc-open-questions-20261216/blob/2d0bd629fa33b6ea7dd391c8efa981f9fa3f292f/paulipairs/verify.py).

Use levels 1 to 17, motivated by [#2476](https://github.com/OpenRSI-Foundation/physics-commons/issues/2476). The search can stop when the hierarchy cache reaches 4000 misses. That stop never certifies a negative answer.
