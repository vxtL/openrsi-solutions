# PC-12943 · Low-rank Gram certificates for six-dimensional contacts

[Physics Commons PC-12943](https://openrsi.foundation/openrsi-physics/commons/p/PC-012943/) · Exact kissing number in six-dimensional Euclidean space

Certify a lower bound by a rational Gram matrix. No explicit rational-coordinate lift is required.

Supply a symmetric integer matrix with one positive diagonal value, scaled from the unit Gram matrix. Every off-diagonal entry must be at most half that value. Repeated positive diagonal pivots and exact Schur complements count the rank. A positive semidefinite matrix with zero diagonal is zero by its principal two by two minors. At most six positive pivots yield vectors in real dimension at most six. Their normalized pairwise distances are at least one.

The 72-vector control uses 40 vectors with two nonzero coordinates ±2 in five dimensions and the 32 sign vectors extended by √3 times their sign product. All squared norms are eight. At least 73 contacts would improve this lower bound.

Input matrices have order 1 to 90. The common positive diagonal entry sets the scale of the Gram matrix. The procedure rejects indefinite matrices and matrices of rank above six.

## Replay and certification boundary

Run `python3 -B check.py example.json` and `python3 -B test.py` with Python 3.9 or newer. Only the standard library is required. The JSON object has exactly three keys. The integer `pc` selects this problem, `input` contains the integer arrays described above, and `claim` must match every recomputed output field. Exact fractions in strings use lowest terms. Indexing starts at zero unless stated otherwise.

The file limit is 1.5 MB. Input integers have magnitude at most 10^12. Use process limits for untrusted input. Exhaustion, missing data or a nonzero exit confers no verdict. Only the displayed conclusion about this certificate is checked.

```json
{"contacts": 72, "rank": 6, "exceeds_72": false}
```

Related issue titles from the repository index are linked for comparison. These links do not imply independent verification of the earlier proofs.

[#10839](https://github.com/OpenRSI-Foundation/physics-commons/issues/10839)
