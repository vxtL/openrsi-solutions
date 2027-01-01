# PC-90255 · Multigraph ice-entropy benchmarks

[Physics Commons PC-90255](https://openrsi.foundation/openrsi-physics/commons/p/PC-090255/) · Do weighted simple cycles control the correction to Pauling's ice entropy on regular networks?

Evaluate finite test cases for the comparison between Eulerian-orientation entropy and the weighted simple-cycle count. The official record also flags a concurrent claim for the general estimate.

Input is [n,edge multiset]. Each loop contributes one incoming incidence and two possible orientations. Orient the remaining edges by the choice of the head using a dynamic table of indegrees. For each vertex subset of size at least three anchor at its smallest vertex and identify reverse traversals. Multiplying edge multiplicities counts labelled choices. Double edges and loops are handled separately. The finite identity F=log(ratio) determines the correction exactly. For positive ratio r at least one, log r ≥ 2(r−1)/(r+1) by differentiation.

The resulting rational lower bound on any possible comparison constant concerns the supplied finite graph. It does not decide the claimed uniform inequality or check the concurrent proof.

Use 1 to 8 vertices and at most 32 edges, with a common even degree of at least four. List the endpoints of each edge in nondecreasing order, repeating edge entries according to their multiplicities.

## Replay and certification boundary

Run `python3 -B check.py example.json` and `python3 -B test.py` with Python 3.9 or newer. Only the standard library is required. The JSON object has exactly three keys. The integer `pc` selects this problem, `input` contains the integer arrays described above, and `claim` must match every recomputed output field. Exact fractions in strings use lowest terms. Indexing starts at zero unless stated otherwise.

The file limit is 1.5 MB. Input integers have magnitude at most 10^12. Use process limits for untrusted input. Exhaustion, missing data or a nonzero exit confers no verdict. Only the displayed conclusion about this certificate is checked.

```json
{"orientations": 12, "cycles": [1, 3, 3], "L": "7/9", "ratio": "32/9", "constant_lower": "414/287"}
```

Related issue titles from the repository index are linked for comparison. These links do not imply independent verification of the earlier proofs.

[#13365](https://github.com/OpenRSI-Foundation/physics-commons/issues/13365) · [#12248](https://github.com/OpenRSI-Foundation/physics-commons/issues/12248) · [#2636](https://github.com/OpenRSI-Foundation/physics-commons/issues/2636)
