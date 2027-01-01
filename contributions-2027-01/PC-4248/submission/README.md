# PC-4248 · Exact separation by QAOA spectral moments

[Physics Commons PC-4248](https://openrsi.foundation/openrsi-physics/commons/p/PC-004248/) · Completeness of QAOA two-qubit correlation spectra for graph isomorphism

Test a pair of graphs with identical shared circuit parameters and exhibit a separating spectral moment.

Input is [number of vertices,first edges,second edges,layers]. Edges are distinct increasing pairs. Each layer lists [a,b,c,d]. They encode the phase (a+ib)/h with positive integral h=√(a²+b²) for exp(−iγ) and a mixer proportional to cI+idX with real c,d. Normalizations are global, so keep Gaussian integer amplitudes starting at one. Each same-bit edge contributes one phase, including the constant in the Hamiltonian. Divide the Z-pair matrix by the final norm squared. The first n power traces determine the characteristic polynomial by Newton identities.

For the two regular six-vertex graphs the certificate exhibits a single separating choice of angles. Matching at a finite list of angles cannot prove universal indistinguishability.

## Replay and certification boundary

Run `python3 -B check.py example.json` and `python3 -B test.py` with Python 3.9 or newer. Only the standard library is required. The JSON object has exactly three keys. The integer `pc` selects this problem, `input` contains the integer arrays described above, and `claim` must match every recomputed output field. Exact fractions in strings use lowest terms. Indexing starts at zero unless stated otherwise.

The file limit is 1.5 MB. Input integers have magnitude at most 10^12. Use process limits for untrusted input. Exhaustion, missing data or a nonzero exit confers no verdict. Only the displayed conclusion about this certificate is checked.

```json
{"moment": 2, "left": "2150624742/244140625", "right": "5894982/390625"}
```

Earlier work is linked for comparison. Its proofs are not part of the certificate.

[#9233](https://github.com/OpenRSI-Foundation/physics-commons/issues/9233)

## Coverage and comparison

This is a certificate of separation at supplied circuit angles. It can distinguish individual pairs with the same degree histogram, beyond a comparison of the degree data in [#9233](https://github.com/OpenRSI-Foundation/physics-commons/issues/9233).

Use 2 to 11 vertices, 1 to 10 layers and an ordered pair i < j for each undirected edge. Each layer entry has absolute value at most 50. The first two entries must have nonzero integral Euclidean norm. The remaining two cannot both vanish.
