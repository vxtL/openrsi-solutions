# PC-90154 · Primal and dual commuting covers of a thresholded Pauli set

[Physics Commons PC-90154](https://openrsi.foundation/openrsi-physics/commons/p/PC-090154/) · Does every set of large Pauli expectations admit a polynomial fractional coloring?

Enclose the optimal fractional cover for a specified state and threshold by dual and primal certificates.

Supply a real state vector, [numerator,denominator] of ε, an integer denominator D, cover rows [weight,labels] and dual rows [label,weight]. Labels use x+2ⁿz for X and Z masks. The magnitude test drops the global Pauli phase, using the absolute signed overlap divided by squared norm. Identity is retained. Every proposed set must commute pairwise and each retained label must receive at least D. Dual feasibility requires the maximum dual mass of any commuting set to be at most D. The recursion either omits one positive vertex or takes it and restricts the remainder to its commuting neighbors.

Each feasible dual total divided by D lower bounds the cost by summing the cover constraints. Equal bounds prove an exact instance optimum. The sample uses a single qubit with two incompatible large expectations and does not settle uniform polynomial growth.

## Replay and certification boundary

Run `python3 -B check.py example.json` and `python3 -B test.py` with Python 3.9 or newer. Only the standard library is required. The JSON object has exactly three keys. The integer `pc` selects this problem, `input` contains the integer arrays described above, and `claim` must match every recomputed output field. Exact fractions in strings use lowest terms. Indexing starts at zero unless stated otherwise.

The file limit is 1.5 MB. Input integers have magnitude at most 10^12. Use process limits for untrusted input. Exhaustion, missing data or a nonzero exit confers no verdict. Only the displayed conclusion about this certificate is checked.

```json
{"vertices": 3, "lower": "2", "upper": "2"}
```

Earlier work is linked for comparison. Its proofs are not part of the certificate.

[#2831](https://github.com/OpenRSI-Foundation/physics-commons/issues/2831) · [#2193](https://github.com/OpenRSI-Foundation/physics-commons/issues/2193)

## Coverage and comparison

This verifier reconstructs the full threshold graph and checks both sides of its fractional cover problem for a specific real pure state. The general arguments in [#2193](https://github.com/OpenRSI-Foundation/physics-commons/issues/2193) and [#2831](https://github.com/OpenRSI-Foundation/physics-commons/issues/2831) do not give this instance optimum.

Use 1 to 5 qubits, a nonzero integer amplitude vector, a rational threshold strictly between zero and one, 1 to 4000 cover rows and at most 28 distinct dual labels. An omitted dual label has weight zero.
