# PC-7276 · Exact facet and relabeling exclusion certificates

[Physics Commons PC-7276](https://openrsi.foundation/openrsi-physics/commons/p/PC-007276/) · Are 4,327,233 facet classes sufficient for the (4,6,2,2) Bell local polytope?

Verify a facet for the binary four-by-six local polytope and optionally exclude specified representatives.

Input is a normal and a list of comparison normals. The 34 coordinates are four A signs, six B signs and the 24 row-major products. They are independent Walsh characters and are affinely equivalent to the probability coordinates with marginals. Enumerating all 1024 assignments fixes the support. The homogeneous tight rows must span dimension 34. Normalize by positive gcd. As an orbit invariant, attach to each setting its absolute marginal and sorted absolute incident coefficients, then sort on each side. Outcome flips only change signs. A mismatch excludes equivalence, whereas a collision is inconclusive.

Each listed comparison must have a different invariant. The example compares a lifted CHSH facet with a positivity facet. No assertion about a missing class in the complete archive follows from a partial list.

Supply a pair [normal, comparison list]. Every normal contains 34 integer entries and must be nonzero. The comparison list may contain up to 3,000 normals. This step excludes equivalence to each supplied normal without checking if the comparison normals themselves define facets.

## Replay and certification boundary

Run `python3 -B check.py example.json` and `python3 -B test.py` with Python 3.9 or newer. Only the standard library is required. The JSON object has exactly three keys. The integer `pc` selects this problem, `input` contains the integer arrays described above, and `claim` must match every recomputed output field. Exact fractions in strings use lowest terms. Indexing starts at zero unless stated otherwise.

The file limit is 1.5 MB. Input integers have magnitude at most 10^12. Use process limits for untrusted input. Exhaustion, missing data or a nonzero exit confers no verdict. Only the displayed conclusion about this certificate is checked.

```json
{"support": 2, "tight": 512, "affine_dimension": 33, "excluded": 1}
```

Related issue titles from the repository index are linked for comparison. These links do not imply independent verification of the earlier proofs.

[#11084](https://github.com/OpenRSI-Foundation/physics-commons/issues/11084)
