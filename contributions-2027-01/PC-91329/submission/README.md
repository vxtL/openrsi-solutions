# PC-91329 · Exact certificates for ambiguous regions in three-qubit tomography

[Physics Commons question](https://openrsi.foundation/openrsi-physics/commons/p/PC-091329/) · [Proof](PROOF.md) · [Sources and preparation](log.md)

**What is certified.** For every simultaneous choice of 54 real axis coordinates in the input box, all six settings fail to identify pure states. For each such choice, each certified branch gives a continuous family of orthogonal state pairs with identical outcome distributions. Different branch and parameter combinations give distinct unordered pairs. The states can change with the axes.

The [example](example.json) certifies 16 disjoint families. Its axes are unnormalized integer triples with lengths around 100. Each of the 54 coordinates can change independently by up to 1/500 inclusive, before normalization. The phase parameter varies independently in the interval [−1/5000, 1/5000]. The largest image-to-radius ratio is bounded by 0.797421 and the largest contraction factor by 0.824103, both rounded up.

**Comparison with existing certificates.** At the central six settings all 45 squared cosines between same-site axes are distinct. Each local triple of axes spans three-space. Thus there are no repeated lines or nontrivial permutations of rows or sites preserving this geometry. For every one of the 90 ordered choices in [the four-degree test of #14079](https://github.com/OpenRSI-Foundation/physics-commons/issues/14079), the four terms sum to zero. The separate comparison checks the center only. All 360 terms are nonsingular. The nonzero signs cancel in every test. The accepted prior obstruction is therefore inconclusive even at the center of this certified failure region.

## Run

Python 3.9 or later with the standard library. No network access or installation is needed. Run in this directory.

```sh
python3 -I -B verify.py example.json
python3 -I -B compare.py
python3 -B -m unittest -v
python3 -B -O -m unittest
```

A certificate passes only with exit code 0 and JSON verdict `CERTIFIED_AMBIGUOUS_BOX`. The bound columns give integer upper bounds in millionths. Any other outcome leaves the claim unverified. Rejected input does not demonstrate identification. The comparison is a separate replay on the fixed example. No degree computation enters the main checker.

[Example output](result.json) · [Degree comparison](comparison.json) · [18 tests](check_output.txt)

## Submit a box

Use the [example](example.json) as the template. Input is an ASCII JSON file at most 65,536 bytes, with no duplicate keys, extra fields, floating point literals or Boolean numbers. Scalars are integers or strings such as `"-17/35"` with a positive denominator, no redundant leading zeros, and at most 12 digits per integer. A rational such as 2 can also be supplied as `"2/1"`.

* `schema` is `"pc91329-v1"`.
* `axes` is an array of six rows, each containing the three sites' axes in Cartesian order. Each coordinate is the midpoint of a closed interval with the common positive half-width `axis_radius`. No axis box may contain the zero vector.
* `phase_radius` is the positive half-width of the real parameter t centered at zero. The phase multiplier in the state is proportional to 1−it.
* `branches` contains 1 through 64 objects. Each has a `center` listing the real and imaginary parts of the three complex coordinates in site order and a positive `radius` for their six real coordinates. All intervals are closed.

A single branch is sufficient. A numerical root at the central axes and t = 0 can suggest a center. Adjust the radii, then certify with the exact program. The checker derives the inverse Jacobian, majorants, and branch separation from scratch. No claimed bounds from the search are trusted.

## Limits

This is a sufficient rejection test for proposed six-setting designs, including continuously many perturbed designs per accepted file. Failure of the test can arise from an unsuitable phase slice, a singular Jacobian, loose estimates, overlapping branches or the input limits. Neither the certificate nor the comparison settles existence over all six-setting schemes.
