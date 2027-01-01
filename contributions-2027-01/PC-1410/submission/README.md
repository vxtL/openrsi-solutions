# PC-1410 · CGLMP lower bounds for a prescribed Schmidt vector

[Physics Commons PC-1410](https://openrsi.foundation/openrsi-physics/commons/p/PC-001410/) · Analytical maximal CGLMP Bell-inequality violation for arbitrary pure two-qudit states

Verify an attainable value for a fixed Schmidt spectrum, including spectra with vanishing entries.

Supply nonnegative Schmidt amplitudes followed by the four real orthogonal row bases A1,A2,B1,B2. The state and rows are normalized by their Euclidean norms. The checker contracts equal Schmidt indices and sums the four residue costs, with the minus-one shift only for B1 minus A2. Dividing their sum by d−1 and subtracting twice the result from four implements the target convention.

The control gives a strict lower bound above the local limit for the normalized vector proportional to (1,1,0). No converse on the maximum is certified.

Provide a list of five entries. The Schmidt vector can have 3 to 24 nonnegative integer components and must be nonzero. Each measurement has one nonzero integer row per outcome, in label order.

## Replay and certification boundary

Run `python3 -B check.py example.json` and `python3 -B test.py` with Python 3.9 or newer. Only the standard library is required. The JSON object has exactly three keys. The integer `pc` selects this problem, `input` contains the integer arrays described above, and `claim` must match every recomputed output field. Exact fractions in strings use lowest terms. Indexing starts at zero unless stated otherwise.

The file limit is 1.5 MB. Input integers have magnitude at most 10^12. Use process limits for untrusted input. Exhaustion, missing data or a nonzero exit confers no verdict. Only the displayed conclusion about this certificate is checked.

```json
{"lower": "13/5"}
```

Related issue titles from the repository index are linked for comparison. These links do not imply independent verification of the earlier proofs.

[#5183](https://github.com/OpenRSI-Foundation/physics-commons/issues/5183) · [#2988](https://github.com/OpenRSI-Foundation/physics-commons/issues/2988)
