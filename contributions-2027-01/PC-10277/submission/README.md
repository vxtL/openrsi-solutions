# PC-10277 · Rational projective witnesses for XXZ states

[Physics Commons PC-10277](https://openrsi.foundation/openrsi-physics/commons/p/PC-010277/) · Projective Bell-locality boundary of XXZ-symmetric two-spin states

Check a Bell separation for a physical XXZ-symmetric two-spin state.

The input contains [t numerator, u numerator, common denominator], Alice and Bob directions as integer triples with integral Euclidean length, then an integer correlation matrix. The Bell-basis eigenvalues are (1+u)/4 twice and (1−u±2t)/4. Each pair correlator is the bilinear form with diagonal (t,t,u) on unit directions. Optimize one side of the classical game by signs of the column sums for each assignment on the smaller side. Zero marginals make a correlator separation sufficient. The CHSH flag uses the sum of the two largest squared singular values.

The verifier requires a strict violation. Its control is a singlet with rational directions. It cannot certify locality in a region where no witness is supplied.

Both direction lists must have between 1 and 100 entries, with at least one list of length at most 15. The matrix has one row per Alice setting and one column per Bob setting.

## Replay and certification boundary

Run `python3 -B check.py example.json` and `python3 -B test.py` with Python 3.9 or newer. Only the standard library is required. The JSON object has exactly three keys. The integer `pc` selects this problem, `input` contains the integer arrays described above, and `claim` must match every recomputed output field. Exact fractions in strings use lowest terms. Indexing starts at zero unless stated otherwise.

The file limit is 1.5 MB. Input integers have magnitude at most 10^12. Use process limits for untrusted input. Exhaustion, missing data or a nonzero exit confers no verdict. Only the displayed conclusion about this certificate is checked.

```json
{"value": "14/5", "local": 2, "CHSH_possible": true}
```

Related issue titles from the repository index are linked for comparison. These links do not imply independent verification of the earlier proofs.

[#14547](https://github.com/OpenRSI-Foundation/physics-commons/issues/14547) · [#8887](https://github.com/OpenRSI-Foundation/physics-commons/issues/8887)
