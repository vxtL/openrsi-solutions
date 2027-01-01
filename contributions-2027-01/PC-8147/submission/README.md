# PC-8147 · Twist-resolved exact box enumeration

[Physics Commons PC-8147](https://openrsi.foundation/openrsi-physics/commons/p/PC-008147/) · Exact twist-resolved counts for three-dimensional box domino tilings

Check all coefficients of the twist polynomial on a small box by independent enumeration.

Input gives the three positive side lengths. Pair the first unoccupied cube with each available positive neighbor. This partitions the tilings without overlap. Linear order visits whole horizontal layers in order of height. Each time a horizontal domino is inserted, sum the determinant with earlier horizontal directions stored in its two columns. An earlier coplanar tile cannot share a column. A parallel pair counts zero even if both squares project onto each other. Accumulate four times the twist in integers and verify divisibility at every leaf.

The example counts every tiling of the 3 by 3 by 2 box. The exponential recursion is a finite reference calculation for testing proposed formulas and gives no polynomial-time bound.

The volume must be even and at most 28. The output contains the complete twist histogram, omitting coefficients that vanish.

## Replay and certification boundary

Run `python3 -B check.py example.json` and `python3 -B test.py` with Python 3.9 or newer. Only the standard library is required. The JSON object has exactly three keys. The integer `pc` selects this problem, `input` contains the integer arrays described above, and `claim` must match every recomputed output field. Exact fractions in strings use lowest terms. Indexing starts at zero unless stated otherwise.

The file limit is 1.5 MB. Input integers have magnitude at most 10^12. Use process limits for untrusted input. Exhaustion, missing data or a nonzero exit confers no verdict. Only the displayed conclusion about this certificate is checked.

```json
{"counts": {"0": 227, "1": 1, "-1": 1}, "total": 229}
```

Related issue titles from the repository index are linked for comparison. These links do not imply independent verification of the earlier proofs.

[#13073](https://github.com/OpenRSI-Foundation/physics-commons/issues/13073) · [#14744](https://github.com/OpenRSI-Foundation/physics-commons/issues/14744)
