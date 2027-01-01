# PC-14479 · Rational enclosures for the Zhang–Yeung functional

[Physics Commons PC-14479](https://openrsi.foundation/openrsi-physics/commons/p/PC-014479/) · Does the Zhang–Yeung inequality hold for all fully separable four-party states?

Enclose the four-register Zhang–Yeung functional in natural units on a supplied separable state.

Input gives a truncation order and a list of [weight,A,B,C,D] terms. Each local integer ray is normalized before mixing by positive weights. To form a reduced matrix use its product-vector Gram matrix. Multiply each row by its normalized weight divided by the squared length of its product ray. This matrix is similar to the symmetrically weighted Gram matrix by a positive diagonal similarity, so it has the same nonzero spectrum as the density matrix.

For each eigenvalue x use the sum of x(1−x)^j/j from j=1 to m. It underestimates −x log x. The remaining sum is bounded by (1−x)^(m+1)/(m+1) by a geometric series, also valid by continuity at zero. The checker bounds total error by the number of mixture terms divided by m+1. It propagates signed coefficients before rounding outward to millionths.

A strictly negative upper endpoint would disprove the inequality. A positive lower endpoint is instance-specific. The control uses two nonorthogonal product states.

## Replay and certification boundary

Run `python3 -B check.py example.json` and `python3 -B test.py` with Python 3.9 or newer. Only the standard library is required. The JSON object has exactly three keys. The integer `pc` selects this problem, `input` contains the integer arrays described above, and `claim` must match every recomputed output field. Exact fractions in strings use lowest terms. Indexing starts at zero unless stated otherwise.

The file limit is 1.5 MB. Input integers have magnitude at most 10^12. Use process limits for untrusted input. Exhaustion, missing data or a nonzero exit confers no verdict. Only the displayed conclusion about this certificate is checked.

```json
{"millionths": [152739, 636256], "negative_certified": false}
```

Earlier work is linked for comparison. Its proofs are not part of the certificate.

[#7509](https://github.com/OpenRSI-Foundation/physics-commons/issues/7509)

## Coverage and comparison

The four local ensembles can all contain nonorthogonal rays. This permits finite tests outside the three-classical-register hypothesis of [#7509](https://github.com/OpenRSI-Foundation/physics-commons/issues/7509).

Use 2 to 200 series terms and 1 to 8 products. Each weight is a positive integer. Each nonzero local vector has 1 to 24 real integer entries, with a common dimension for each party across products. An interval containing zero is inconclusive.
