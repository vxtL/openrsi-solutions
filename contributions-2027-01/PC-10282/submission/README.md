# PC-10282 · Cut lower certificates and tree protocols for stabilizer extraction

[Physics Commons PC-10282](https://openrsi.foundation/openrsi-physics/commons/p/PC-010282/) · Bell-pair budgets for exact stabilizer syndrome extraction on cyclic processor networks

Bound both the integer cut minimum and the true operational minimum for a cyclic network.

Input gives the processor count, graph edges, processor of each qubit, stabilizer generators, dual denominator, weighted cuts [mask,weight] and a spanning tree by edge index. Labels use x+2ⁿz. Restriction of the row space to either side of a cut has kernel the words supported on its complement. The two restriction ranks minus full rank therefore give the required log Schmidt rank. The checker sums the cut inequalities with nonnegative weights, checks edge loads and rounds the lower bound up.

For the tree upper bound root the tree and consider the pure vectorized syndrome projector from the problem. Its Schmidt supports across child subtrees contain all child indices needed to expand the parent support. Indeed a vector orthogonal to a child support has zero contraction with the global vector and hence with each independent parent Schmidt vector. Starting at the root, prepare the corresponding coefficient tensor, teleport each child index along its edge and apply the subtree support isometry recursively. Each edge uses exactly its cut rank in Bell pairs. Local Bell projections onto the input and Pauli corrections give the syndrome instrument by the projector resource equivalence in the statement. Stabilizer phases change neither the supports' dimensions nor the cost.

A matching integer sandwich fixes the operational minimum for this instance. The verifier makes no assertion that all cut-feasible allocations suffice.

## Replay and certification boundary

Run `python3 -B check.py example.json` and `python3 -B test.py` with Python 3.9 or newer. Only the standard library is required. The JSON object has exactly three keys. The integer `pc` selects this problem, `input` contains the integer arrays described above, and `claim` must match every recomputed output field. Exact fractions in strings use lowest terms. Indexing starts at zero unless stated otherwise.

The file limit is 1.5 MB. Integer magnitudes in the input arrays must be strictly below 2^80. Use process limits for untrusted input. Exhaustion, missing data or a nonzero exit confers no verdict. Only the displayed conclusion about this certificate is checked.

```json
{"lower": 2, "tree_costs": [1, 1], "upper": 2}
```

Earlier work is linked for comparison. Its proofs are not part of the certificate.

[#6656](https://github.com/OpenRSI-Foundation/physics-commons/issues/6656)

## Coverage and comparison

The gap construction in [#6656](https://github.com/OpenRSI-Foundation/physics-commons/issues/6656) precludes treating arbitrary cut-feasible budgets as protocols. This checker independently verifies a weighted-cut lower certificate and a constructive tree upper certificate on the supplied network.

Use 3 to 12 processors, at least as many edges as processors, 1 to 40 qubits, 1 to 150 generator labels and at most 4096 weighted cuts. Unequal bounds leave the operational minimum unresolved.
