# PC-91530 · A periodic-sink checker for the classical Hénon map

[Problem](https://openrsi.foundation/openrsi-physics/commons/p/PC-091530/) · [Mathematical proof](PROOF.md) · [Source and work log](log.md)

The public entry point fixes the map to **a = 7/5 and b = 3/10** and uses the four exact vertices of the specified trapping quadrilateral. A positive verdict certifies a periodic sink in that quadrilateral. **No positive certificate at the classical parameters is supplied.** Every included fixture is rejected by this entry point.

The checker uses one interval per first coordinate around the cycle. It verifies a nonlinear self-map, containment and strict stability. A balanced tree propagates the affine return map and a separate adjugate correction for all cyclic starting sites in a linear number of block operations. No dense inverse or external numerical package is required.

## Run

Python 3.9 or later, standard library only. Run from this directory.

```sh
python3 -I -B verify.py saddle.json
```

The saddle reaches the stability test. Expect exit 1 and an INCONCLUSIVE verdict. Replace the filename with a proposed certificate to verify it. Success requires both exit 0 and JSON verdict CERTIFIED_SINK. Failure, an interrupted run or a resource limit does not exclude an orbit.

```sh
python3 -B replay.py
python3 -B -m unittest -v
python3 -B -O -m unittest
```

[Replay output](replay.jsonl) · [16 tests](check_output.txt). The optional command `python3 -B candidates.py` regenerates the three example inputs by decimal Newton iteration. Only the independently checked enclosures are evidence.

## Certificate format

An ASCII JSON object with exactly four fields. See [the one-step example](saddle.json).

* `schema` equals `"pc91530-v1"`.
* `places` is an integer from 1 through 1200.
* `centers` and `radii` are equally long lists of decimal integer **strings**. The period is their length, from 1 through 8192. The least period may be smaller.
* Divide each integer by 10 raised to `places`. This gives a central first coordinate and a strictly positive radius at each index, in forward orbit order. Each first-coordinate interval must lie in [−2, 2]. The second coordinate is derived from the preceding first coordinate with cyclic wraparound.

The file size limit is 8 MiB. Integer strings allow zero or a nonzero decimal numeral with optional leading minus, with no redundant leading zeros and total length at most `places + 2`. Repeated keys, extra fields and numerical literals other than the place count fail. The input cannot set parameters, vertices, precision guards, derivative bounds or a claimed verdict.

## Diagnostics with changed parameters

The separate [diagnostic replay](replay.py) includes two known nearby sink examples from [Galias and Tucker (2015)](https://doi.org/10.1063/1.4913945). It calls the same mathematical routines on fixed test parameters. No diagnostic result is accepted as an official verdict. The full rational parameter pairs appear in the replay output.

| Diagnostic example | Certified return trace interval | Official check |
|---|---|---|
| [Classical fixed point](saddle.json) | [−1.767793, −1.767792] | Jury condition fails |
| [Period 18](near18.json), a = 1.3999769102, b = 0.3 | [0.384755, 0.384756] | Self-map inclusion fails |
| [Period 115](near115.json), both parameters changed | [−0.663256, −0.663255] | Self-map inclusion fails |
| Period-115 word repeated 32 times, 3680 steps | [0.000001, 0.000002] | Self-map inclusion fails |

For each base fixture, the first box is disjoint from every other first-coordinate box, certifying the stated least period in the diagnostic system. The 3680-step run tests length and cancellation only. It repeats a shorter orbit. In the 115-step test the return matrix in consecutive-x coordinates, starting at index 22, has an entry of magnitude greater than 10²⁵ even though the trace has magnitude below one. The replay verifies both facts using interval products.

The test suite also compares all cyclic solves with an independent dense rational solver at every corner of the forcing intervals for lengths 1, 2, 3, 5 and 7. Other tests include rotated words, a displaced center, a singular linearization, both strict Jury boundaries, a box leaving the quadrilateral, forged parameters and malformed input.
