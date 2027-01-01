# PC-10279 · Exact equatorial GHZ visibility witnesses

[Physics Commons PC-10279](https://openrsi.foundation/openrsi-physics/commons/p/PC-010279/) · Exact projective Bell-locality threshold of the noisy three-qubit GHZ state

Bound the projective visibility threshold of the noisy GHZ state using full equatorial correlations.

Supply three lists of planar integer pairs of integral positive radius and a coefficient tensor in matching order. The X,Y spin matrix has lower off-diagonal entry x+iy. The GHZ expectation is the real part of the product of the three such entries, after normalization. White noise contributes zero. A deterministic strategy is optimal classically by linearity. Fixing the first response to +1 costs nothing by simultaneous sign reversal at two parties. The entire third response is then optimized coordinatewise.

The returned ratio of the local bound to the positive pure score is an upper bound. The small Mermin example illustrates normalization only and does not improve the record.

Order the parties so that the first two setting counts sum to at most 19. No party may exceed 128 settings. If the setting counts are a, b and c, the work bound is a × b × c × 2^(a + b − 1) ≤ 20,000,000.

## Replay and certification boundary

Run `python3 -B check.py example.json` and `python3 -B test.py` with Python 3.9 or newer. Only the standard library is required. The JSON object has exactly three keys. The integer `pc` selects this problem, `input` contains the integer arrays described above, and `claim` must match every recomputed output field. Exact fractions in strings use lowest terms. Indexing starts at zero unless stated otherwise.

The file limit is 1.5 MB. Input integers have magnitude at most 10^12. Use process limits for untrusted input. Exhaustion, missing data or a nonzero exit confers no verdict. Only the displayed conclusion about this certificate is checked.

```json
{"local": 2, "pure": "4", "visibility_upper": "1/2"}
```

Related issue titles from the repository index are linked for comparison. These links do not imply independent verification of the earlier proofs.

[#10815](https://github.com/OpenRSI-Foundation/physics-commons/issues/10815) · [#10986](https://github.com/OpenRSI-Foundation/physics-commons/issues/10986)
