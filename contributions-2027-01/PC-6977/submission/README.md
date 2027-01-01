# PC-6977 · Classical facet rank and a GHZ separation test

[Physics Commons PC-6977](https://openrsi.foundation/openrsi-physics/commons/p/PC-006977/) · Can a multipartite XOR game expose a common classical and quantum facet?

Check whether a full-correlation XOR functional defines a classical facet, and whether an explicit equatorial GHZ strategy separates it.

Input gives one list of local angles per party in quarter turns, then the flattened integer functional in product order. Absolute weights specify the input law up to normalization, signs specify the winning parity. Exhaust all deterministic assignments. Appending a 1 to the tight correlation rows converts affine dimension to rank minus one. The classical body has full dimension because the local sign vectors span and overall sign reversal preserves the set. On GHZ the product expectation is the cosine of the sum of angles, by the two off-diagonal matrix elements.

For a facet with positive GHZ advantage the answer for this game is negative. Absence of separation by this strategy says nothing about the full quantum set.

Supply a pair [angle lists, weights]. Each party has at least two settings. The total number of settings is at most 13, with at most 90 joint input tuples. A classical facet has dimension one less than the ambient dimension. Payoff below perfect play requires the local score to be strictly below the sum of absolute weights.

## Replay and certification boundary

Run `python3 -B check.py example.json` and `python3 -B test.py` with Python 3.9 or newer. Only the standard library is required. The JSON object has exactly three keys. The integer `pc` selects this problem, `input` contains the integer arrays described above, and `claim` must match every recomputed output field. Exact fractions in strings use lowest terms. Indexing starts at zero unless stated otherwise.

The file limit is 1.5 MB. Input integers have magnitude at most 10^12. Use process limits for untrusted input. Exhaustion, missing data or a nonzero exit confers no verdict. Only the displayed conclusion about this certificate is checked.

```json
{"local": 2, "algebraic": 4, "dimension": 7, "ambient": 8, "ghz": 4, "separated": true}
```

Related issue titles from the repository index are linked for comparison. These links do not imply independent verification of the earlier proofs.

[#7751](https://github.com/OpenRSI-Foundation/physics-commons/issues/7751)
