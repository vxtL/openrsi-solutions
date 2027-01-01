# PC-90129 · Antipodal spectral witnesses for row operations

[Physics Commons PC-90129](https://openrsi.foundation/openrsi-physics/commons/p/PC-090129/) · Can row permutation and rephasing give every three-qubit gate an antipodal spectrum?

Verify row permutation and rephasing certificates on a given three-qubit unitary.

Input is an 8 by 8 Gaussian integer matrix, the row selection permutation and eight Gaussian integer phases, with complex numbers encoded as pairs. Verify that the rows are orthogonal with one common positive norm, and independently check equal nonzero phase moduli. Normalize both factors implicitly. A common phase may always be divided out. The first and third traces vanish exactly if elementary symmetric coefficients one and three vanish by Newton identities. Unitarity relates coefficients of orders j and 8−j by conjugation and the determinant, so the polynomial is even including multiplicities.

The verified instance admits a spectrum invariant under negation. No measure or universal statement follows.

## Replay and certification boundary

Run `python3 -B check.py example.json` and `python3 -B test.py` with Python 3.9 or newer. Only the standard library is required. The JSON object has exactly three keys. The integer `pc` selects this problem, `input` contains the integer arrays described above, and `claim` must match every recomputed output field. Exact fractions in strings use lowest terms. Indexing starts at zero unless stated otherwise.

The file limit is 1.5 MB. Input integers have magnitude at most 10^12. Use process limits for untrusted input. Exhaustion, missing data or a nonzero exit confers no verdict. Only the displayed conclusion about this certificate is checked.

```json
{"antipodal": true}
```

Earlier work is linked for comparison. Its proofs are not part of the certificate.

[#12374](https://github.com/OpenRSI-Foundation/physics-commons/issues/12374) · [#2013](https://github.com/OpenRSI-Foundation/physics-commons/issues/2013) · [#2030](https://github.com/OpenRSI-Foundation/physics-commons/issues/2030)

## Coverage and comparison

The original script in [#1725](https://github.com/OpenRSI-Foundation/physics-commons/issues/1725) tests for an obstruction over all permutations. Here one explicit permutation and phase vector suffice to certify a positive instance by vanishing odd traces. Compare the [earlier script](https://github.com/DelicateNorman/pc-open-questions-20261216/blob/82fc90862f9b01714fe7789d776e5d98a449a8ae/antipodal/verify.py).

The eight phase representatives must all have the same positive squared modulus. Even though the input uses integers, normalization can include a square root. No assumptions from [#2013](https://github.com/OpenRSI-Foundation/physics-commons/issues/2013), [#2030](https://github.com/OpenRSI-Foundation/physics-commons/issues/2030) or [#12374](https://github.com/OpenRSI-Foundation/physics-commons/issues/12374) on the neighborhood or orbit of the input are needed.
