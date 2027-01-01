# PC-10280 · W-state violations with lower-order marginals

[Physics Commons PC-10280](https://openrsi.foundation/openrsi-physics/commons/p/PC-010280/) · Exact projective Bell-locality threshold of the noisy three-qubit W state

Bound the visibility of the W state by a finite Bell functional that can include arbitrary one- and two-site terms.

Input gives each party's list of directions in the XZ plane with integral positive length, followed by terms [coefficient,i,j,k]. Here zero denotes the identity and settings start at one. A constant term is forbidden. For each term contract the three single-excitation basis vectors of W on both sides. All listed nonconstant correlations vanish in white noise. Enumerating complete local sign assignments retains every marginal constraint.

The control has score three against a local limit of two. A tighter threshold needs a stronger certificate. This does not claim the best known visibility.

The three direction lists must be nonempty and contain at most 19 settings in total. Use 1 to 2,000 terms. The number of terms times two raised to the total number of settings must be at most 6,000,000.

## Replay and certification boundary

Run `python3 -B check.py example.json` and `python3 -B test.py` with Python 3.9 or newer. Only the standard library is required. The JSON object has exactly three keys. The integer `pc` selects this problem, `input` contains the integer arrays described above, and `claim` must match every recomputed output field. Exact fractions in strings use lowest terms. Indexing starts at zero unless stated otherwise.

The file limit is 1.5 MB. Input integers have magnitude at most 10^12. Use process limits for untrusted input. Exhaustion, missing data or a nonzero exit confers no verdict. Only the displayed conclusion about this certificate is checked.

```json
{"local": 2, "pure": "3", "visibility_upper": "2/3"}
```

Related issue titles from the repository index are linked for comparison. These links do not imply independent verification of the earlier proofs.

[#11037](https://github.com/OpenRSI-Foundation/physics-commons/issues/11037)
