# PC-90155 · Distance certificates for sparse non-CSS stabilizer codes

[Physics Commons PC-90155](https://openrsi.foundation/openrsi-physics/commons/p/PC-090155/) · Do weight-four stabilizer generators force a square-root upper bound on distance?

Measure the distance-to-square-root ratio of a finite code with a weight-four presentation.

Input is [n,generator labels]. A label is the X support mask plus 2ⁿ times its Z support mask. Pairwise symplectic orthogonality permits choosing commuting Hermitian lifts of a basis and defines a valid code. Redundancies describe phase-free generators. Test each Pauli in increasing weight, excluding both words detected by the checks and words in their row span. The first survivor has minimum logical weight even for degenerate codes.

The five-qubit perfect code is a regression case. Its squared ratio gives a lower constraint on the square of any absolute constant. A bounded search gives no asymptotic conclusion.

## Replay and certification boundary

Run `python3 -B check.py example.json` and `python3 -B test.py` with Python 3.9 or newer. Only the standard library is required. The JSON object has exactly three keys. The integer `pc` selects this problem, `input` contains the integer arrays described above, and `claim` must match every recomputed output field. Exact fractions in strings use lowest terms. Indexing starts at zero unless stated otherwise.

The file limit is 1.5 MB. Integer magnitudes in the input arrays must be strictly below 2^44. Use process limits for untrusted input. Exhaustion, missing data or a nonzero exit confers no verdict. Only the displayed conclusion about this certificate is checked.

```json
{"k": 1, "distance": 3, "logical": 71, "ratio_squared": "9/5"}
```

Earlier work is linked for comparison. Its proofs are not part of the certificate.

[#6258](https://github.com/OpenRSI-Foundation/physics-commons/issues/6258) · [#12989](https://github.com/OpenRSI-Foundation/physics-commons/issues/12989) · [#11042](https://github.com/OpenRSI-Foundation/physics-commons/issues/11042) · [#12726](https://github.com/OpenRSI-Foundation/physics-commons/issues/12726) · [#12259](https://github.com/OpenRSI-Foundation/physics-commons/issues/12259) · [#12131](https://github.com/OpenRSI-Foundation/physics-commons/issues/12131) · [#2425](https://github.com/OpenRSI-Foundation/physics-commons/issues/2425) · [#12160](https://github.com/OpenRSI-Foundation/physics-commons/issues/12160) · [#12410](https://github.com/OpenRSI-Foundation/physics-commons/issues/12410) · [#12175](https://github.com/OpenRSI-Foundation/physics-commons/issues/12175)

## Coverage and comparison

This finite check takes arbitrary commuting generators of weight at most four. It verifies the minimum logical weight without first requiring the CSS or overlap hypotheses of [#12259](https://github.com/OpenRSI-Foundation/physics-commons/issues/12259) or [#12410](https://github.com/OpenRSI-Foundation/physics-commons/issues/12410).

Use 1 to 22 qubits and 1 to 80 nonzero generators. The distance search ends at weight five. If no logical word is found within that budget, the run supplies no exact distance. A finite ratio alone cannot settle the existence of a universal constant.
