# PC-7724 · Strict Schmidt-rank-two partial-transpose witnesses

[Physics Commons PC-7724](https://openrsi.foundation/openrsi-physics/commons/p/PC-007724/) · All-copy undistillability on the rank-deficient c = 0 edge of the DiVincenzo canonical NPT family near the PPT boundary

Check a strict negative expectation of the partial transpose on the canonical c=0 line within the one-copy undistillable window.

Input is [local dimension,copies,p numerator,p denominator,[a,b,c,d]]. The last four vectors mean a⊗c+b⊗d across the two full registers. This proves Schmidt rank at most two. In each digit, multiplication by the partial transpose scaled by hD(D−1) gives the numerator r of p=r/h on every pair. On equal pairs add (h−r)(D−1) times the entry and subtract r times the sum over all equal digits, with other digits unchanged. This is the partial transpose of the swap term. Apply the local rules at consecutive digits and divide the final quadratic form by the scale to the power of the copy number and by squared norm.

An alternating numerical search suggested the integer control. Replaying it needs no numerical optimizer. At D=3, p=4/7 and two copies the negative sign confirms distillability at the known endpoint. It gives no answer in an entire neighborhood of 1/2.

## Replay and certification boundary

Run `python3 -B check.py example.json` and `python3 -B test.py` with Python 3.9 or newer. Only the standard library is required. The JSON object has exactly three keys. The integer `pc` selects this problem, `input` contains the integer arrays described above, and `claim` must match every recomputed output field. Exact fractions in strings use lowest terms. Indexing starts at zero unless stated otherwise.

The file limit is 1.5 MB. Input integers have magnitude at most 10^12. Use process limits for untrusted input. Exhaustion, missing data or a nonzero exit confers no verdict. Only the displayed conclusion about this certificate is checked.

```json
{"integer_form": -460, "expectation": "-115/6490197", "distillable": true}
```

Earlier work is linked for comparison. Its proofs are not part of the certificate.

[#9400](https://github.com/OpenRSI-Foundation/physics-commons/issues/9400)

## Coverage and comparison

The checker evaluates supplied real Schmidt-rank-two witnesses at fixed parameters. The exclusion window in [#9400](https://github.com/OpenRSI-Foundation/physics-commons/issues/9400) is a lower bound on the location of any positive test, not the criterion used here.

Use 3 ≤ D ≤ 32, 2 ≤ n ≤ 6 and Dⁿ ≤ 400. With p = r/h, the input must satisfy 1/2 < p ≤ 2(D−1)/(3D−2). Each of the four factor vectors has Dⁿ entries. A witness at a single p does not imply distillability arbitrarily close to the boundary.
