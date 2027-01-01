# PC-5142 · Exact twentieth-root transition certificates

[Physics Commons PC-5142](https://openrsi.foundation/openrsi-physics/commons/p/PC-005142/) · Maximum number of mutually unbiased bases in dimension ten

Verify a proposed lower bound for the number of ten-dimensional mutually unbiased bases in a cyclotomic ansatz.

The computational basis is implicit. Each input matrix gives the ten rows of a new basis by integer exponents of a primitive twentieth root, scaled by 1/√10. Within a basis the phase sum must vanish. Across bases its squared modulus must be ten. Reduce integer polynomials modulo the cyclotomic polynomial x⁸−x⁶+x⁴−x²+1. This is exact because the primitive root has this minimal polynomial. Diagonal norms and unbiasedness against the coordinate basis follow from flatness.

The sample is a product triple. Acceptance of three bases does not imply extendibility, and this phase alphabet need not contain an optimal family.

## Replay and certification boundary

Run `python3 -B check.py example.json` and `python3 -B test.py` with Python 3.9 or newer. Only the standard library is required. The JSON object has exactly three keys. The integer `pc` selects this problem, `input` contains the integer arrays described above, and `claim` must match every recomputed output field. Exact fractions in strings use lowest terms. Indexing starts at zero unless stated otherwise.

The file limit is 1.5 MB. Input integers have magnitude at most 10^12. Use process limits for untrusted input. Exhaustion, missing data or a nonzero exit confers no verdict. Only the displayed conclusion about this certificate is checked.

```json
{"bases_including_coordinates": 3}
```

Earlier work is linked for comparison. Its proofs are not part of the certificate.

[#6976](https://github.com/OpenRSI-Foundation/physics-commons/issues/6976) · [#15561](https://github.com/OpenRSI-Foundation/physics-commons/issues/15561) · [#3423](https://github.com/OpenRSI-Foundation/physics-commons/issues/3423) · [#11325](https://github.com/OpenRSI-Foundation/physics-commons/issues/11325) · [#7646](https://github.com/OpenRSI-Foundation/physics-commons/issues/7646)

## Coverage and comparison

This is a construction test for a whole family of flat bases. It checks all pairwise transition magnitudes exactly without requiring membership in the specific families studied in [#11325](https://github.com/OpenRSI-Foundation/physics-commons/issues/11325) or [#15561](https://github.com/OpenRSI-Foundation/physics-commons/issues/15561).

Supply 1 to 10 matrices, each with 10 rows and 10 entries per row. A fourth basis, counting the implicit coordinate basis, would improve the lower bound. The restrictions in [#3423](https://github.com/OpenRSI-Foundation/physics-commons/issues/3423) concern particular incident transitions and still apply.
