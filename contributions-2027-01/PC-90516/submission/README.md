# PC-90516 · Return words and the complete interchange spectrum

[Physics Commons PC-90516](https://openrsi.foundation/openrsi-physics/commons/p/PC-090516/) · Does the interchange spectrum determine the number of triangles?

Compare the unlabelled interchange spectra of two small simple graphs, including disconnected graphs.

Supply [n,edges G,edges H]. A length-k word of edge transpositions closes from one configuration precisely when its product is the identity. The k-th trace is therefore n! times the number of such words. The sign of a transposition makes odd traces zero. A differing even moment proves inequality. If all moments through n! match, Newton identities give identical characteristic polynomials. Count triangles independently from common neighbors.

The sample compares a triangle plus an isolated vertex with a three-edge path. Exact agreement with different triangle counts would yield a counterexample. The program admits up to 24 sites but stops without a verdict if the state or moment budgets run out.

## Early stopping by spectral support

At length 2j the number of closed words is the sum of the squared endpoint multiplicities after j transpositions. Reverse the second half to see the bijection. This is also the jth moment of the normalized spectrum of A². If the two graphs agree through that moment, extend their common Hankel matrix when j is even. Its first zero pivot at index r gives a monic polynomial of degree r with squared norm zero for both spectral measures. Thus both supports lie in its real zeros. Moments of order zero through r−1 determine the weights on this common finite set by Vandermonde inversion. The original spectrum is symmetric by permutation parity, including a possible atom at zero, so equal squared distributions give equal full spectra on the same number of sites.

Each graph uses the same 1 to 24 vertices. List each undirected edge exactly once, with the smaller endpoint first. The iteration stops after at most 140 half-length steps. The product of the current state count and edge count cannot exceed 1,800,000 at a step.

## Replay and certification boundary

Run `python3 -B check.py example.json` and `python3 -B test.py` with Python 3.9 or newer. Only the standard library is required. The JSON object has exactly three keys. The integer `pc` selects this problem, `input` contains the integer arrays described above, and `claim` must match every recomputed output field. Exact fractions in strings use lowest terms. Indexing starts at zero unless stated otherwise.

The file limit is 1.5 MB. Input integers have magnitude at most 10^12. Use process limits for untrusted input. Exhaustion, missing data or a nonzero exit confers no verdict. Only the displayed conclusion about this certificate is checked.

```json
{"triangles": [1, 0], "equal": false, "first_moment": 4, "returns": [27, 17]}
```

Related issue titles from the repository index are linked for comparison. These links do not imply independent verification of the earlier proofs.

[#5615](https://github.com/OpenRSI-Foundation/physics-commons/issues/5615) · [#4489](https://github.com/OpenRSI-Foundation/physics-commons/issues/4489) · [#4436](https://github.com/OpenRSI-Foundation/physics-commons/issues/4436)
