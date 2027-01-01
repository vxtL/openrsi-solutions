# PC-15173 · Independent-set occupation and extremal ratios

[Physics Commons PC-15173](https://openrsi.foundation/openrsi-physics/commons/p/PC-015173/) · Uniform gap between maximum and mean occupation in triangle-free graphs

Give an upper bound on the possible uniform separation δ for the hard-core gas.

Input is [vertex count, sorted-endpoint edges]. A common neighbor of adjacent vertices invalidates the certificate. On each induced subgraph use the deletion identity I(G)=I(G−v)+xI(G−N[v]). The leading degree is the maximum packing, while the logarithmic derivative at one is the mean occupation. Thus α I(1)/I′(1)−1 bounds every admissible universal δ from above.

The example is the Petersen graph. A finite collection of positive ratios cannot certify a positive uniform gap.

Use 1 to 32 vertices. Each edge is a pair [i, j] with i < j. Duplicate edges and triangles are rejected.

## Replay and certification boundary

Run `python3 -B check.py example.json` and `python3 -B test.py` with Python 3.9 or newer. Only the standard library is required. The JSON object has exactly three keys. The integer `pc` selects this problem, `input` contains the integer arrays described above, and `claim` must match every recomputed output field. Exact fractions in strings use lowest terms. Indexing starts at zero unless stated otherwise.

The file limit is 1.5 MB. Input integers have magnitude at most 10^12. Use process limits for untrusted input. Exhaustion, missing data or a nonzero exit confers no verdict. Only the displayed conclusion about this certificate is checked.

```json
{"coefficients": [1, 10, 30, 30, 5], "alpha": 4, "mean": "45/19", "delta_upper": "31/45"}
```

Related issue titles from the repository index are linked for comparison. These links do not imply independent verification of the earlier proofs.

[#4710](https://github.com/OpenRSI-Foundation/physics-commons/issues/4710)
