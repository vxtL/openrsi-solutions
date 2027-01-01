# PC-13637 · Infinite-lag realizability from a finite hidden process

[Physics Commons PC-13637](https://openrsi.foundation/openrsi-physics/commons/p/PC-013637/) · Terminal density of the one-dimensional lattice gas with prescribed nearest-neighbour correlation alpha

Verify a stationary binary process with the specified nearest-neighbor law and exactly independent pairs at every longer separation.

Input gives initial weights w, a transition weight matrix M with common row sum h, binary emission labels f and the target α as a numerator-denominator pair. Start the chain in w divided by its sum. Stationarity and stochasticity give a two-sided stationary extension. For lag j the covariance is the weighted inner product of f with (M/h)^j applied to f−ρ. By Cayley–Hamilton, d consecutive zeros beginning at lag two force all subsequent covariances to vanish for a d-state chain. No finite mixing-time approximation enters.

The control emits 1 on the adjacent bit pattern 10 in an independent fair bit stream, with α=0 and density 1/4. This is a realizability witness only, below the known record.

The number of hidden states is between 1 and 60. The integer weights must be nonnegative, with positive total initial weight and positive common transition row sum. The numerator and denominator specify a rational parameter in [0,1) other than 1/2. The emitted density must be positive.

## Replay and certification boundary

Run `python3 -B check.py example.json` and `python3 -B test.py` with Python 3.9 or newer. Only the standard library is required. The JSON object has exactly three keys. The integer `pc` selects this problem, `input` contains the integer arrays described above, and `claim` must match every recomputed output field. Exact fractions in strings use lowest terms. Indexing starts at zero unless stated otherwise.

The file limit is 1.5 MB. Input integers have magnitude at most 10^12. Use process limits for untrusted input. Exhaustion, missing data or a nonzero exit confers no verdict. Only the displayed conclusion about this certificate is checked.

```json
{"density_lower": "1/4", "alpha": "0", "all_lags": true}
```

Related issue titles from the repository index are linked for comparison. These links do not imply independent verification of the earlier proofs.

[#6461](https://github.com/OpenRSI-Foundation/physics-commons/issues/6461) · [#10670](https://github.com/OpenRSI-Foundation/physics-commons/issues/10670) · [#10153](https://github.com/OpenRSI-Foundation/physics-commons/issues/10153)
