# PC-90463 · Exact Knill–Laflamme compression on sparse real encodings

[Physics Commons PC-90463](https://openrsi.foundation/openrsi-physics/commons/p/PC-090463/) · What is the maximum logical dimension of a nine-qubit distance-two quantum code?

Check a candidate error-detecting code of nine qubits directly from its sparse columns, allowing real nonadditive codes.

Supply columns as lists of distinct [basis index,nonzero amplitude] pairs. Enforce orthogonality without requiring equal norms. For each X, Z and XZ (the latter differs from Y by a global phase), apply the signed permutation in the full 512-dimensional space. Compression must be diagonal and the diagonal divided by each squared column norm must be constant. This includes nonzero scalars. Linear combinations then cover every single-qubit operator.

The control pairs each word of weight one or three with its complement. Its 93 columns are below the known lower bound. The verifier also accepts larger families within its resource limits. No upper bound is claimed.

## Replay and certification boundary

Run `python3 -B check.py example.json` and `python3 -B test.py` with Python 3.9 or newer. Only the standard library is required. The JSON object has exactly three keys. The integer `pc` selects this problem, `input` contains the integer arrays described above, and `claim` must match every recomputed output field. Exact fractions in strings use lowest terms. Indexing starts at zero unless stated otherwise.

The file limit is 1.5 MB. Input integers have magnitude at most 10^12. Use process limits for untrusted input. Exhaustion, missing data or a nonzero exit confers no verdict. Only the displayed conclusion about this certificate is checked.

```json
{"K": 93, "distance_at_least": 2, "checked": 27}
```

Earlier work is linked for comparison. Its proofs are not part of the certificate.

[#12435](https://github.com/OpenRSI-Foundation/physics-commons/issues/12435) · [#4203](https://github.com/OpenRSI-Foundation/physics-commons/issues/4203)

## Coverage and comparison

The original checker in [#3636](https://github.com/OpenRSI-Foundation/physics-commons/issues/3636) accepts graph-based codes or enumerator data. This one tests a supplied real subspace directly, without a graph representation, a purity assumption or equal column norms. Compare the [earlier script](https://github.com/QingyunQian/OpenProblemHunter/blob/3bffc8f19399af01cb432ace598fe3b8eb189112/proposals/optimal-dimension-9-qubit-distance-2-codes/verify.py).

Use 1 to 128 nonzero columns with at most 10000 entries in total. Indices range from 0 to 511. The demonstration gives dimension 93, below the known 100. A certificate at 101 or above would improve the lower bound, subject to the exclusions in [#4203](https://github.com/OpenRSI-Foundation/physics-commons/issues/4203) and [#12435](https://github.com/OpenRSI-Foundation/physics-commons/issues/12435).
