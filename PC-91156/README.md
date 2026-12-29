# Certified counts of planar Newtonian equilibria over input intervals

**PC-91156 · one-sided verifier, 2026-12-29.** [Original question](https://github.com/OpenRSI-Foundation/physics-commons/issues/10275) · [Arustamyan et al.](https://arxiv.org/abs/2106.11416) · [soundness argument](PROOF.md).

For each $2\le n\le9$ the files below specify a closed, full-dimensional box of site coordinates and masses. **Every** configuration in each box has exactly $5n-5$ equilibria, all nondegenerate. A control with the same nominal three positions and lower masses has just four. None exceeds the conjectured maximum. No uniform upper bound is claimed.

| Input | Independent variation in each of the $3n$ numbers | Minima | Saddles | Exact total | Quadtree cells visited |
|---|---:|---:|---:|---:|---:|
| [2 sites](family2.json) | ±0.0001 | 2 | 3 | 5 | 901 |
| [3 sites](family3.json) | ±0.0001 | 4 | 6 | 10 | 1,629 |
| [4 sites](family4.json) | ±0.00001 | 6 | 9 | 15 | 2,397 |
| [5 sites](family5.json) | ±0.00001 | 8 | 12 | 20 | 3,349 |
| [6 sites](family6.json) | ±0.00001 | 10 | 15 | 25 | 4,861 |
| [7 sites](family7.json) | ±0.000001 | 12 | 18 | 30 | 6,565 |
| [8 sites](family8.json) | ±0.0000001 | 14 | 21 | 35 | 10,565 |
| [9 sites](family9.json) | ±0.0000001 | 16 | 24 | 40 | 16,821 |
| [3-site control](sparse.json) | ±0.0001 | 1 | 3 | 4 | 1,021 |

## Reproduce

Python 3.9+, standard library only. Run from this directory.

```sh
python3 -B -m unittest -v
python3 -OB -m unittest -q
python3 -B replay.py | diff -u results.jsonl -
```

[Results](results.jsonl) contain each ordered list of types and the coverage statistics. The replay recomputes all nine certificates in complete mode. The [tests](test_verify.py) include omitted, repeated, spurious and degenerate roots, an illegal pole, uncertain masses, JSON controls and arithmetic cross-checks.

## Use on a new candidate

```sh
python3 -B verify.py -- family3.json
python3 -B verify.py --complete --budget 250000 -- family3.json
```

For an actual certificate check require **both exit 0 and a single JSON object whose counterexample field is the Boolean true**. Option parsing (for instance --help) can terminate without checking any certificate. Always put the filename after -- as above. A positive result certifies a strict counterexample by the generic lower bound. Exit **1** means all requested checks succeeded and the witness did not cross the threshold. Both examples here intentionally return 1. Exit **2** means invalid or inconclusive, including insufficient subdivision budget. No count is inferred from a failed run. Default mode permits a partial list. Complete mode also requires a proof that the whole punctured plane has no other roots.

Input is a JSON object with exactly three keys.

* `sites` lists triples of nominal Cartesian coordinates and mass. The origin is fixed. There must be 2 to 1,000 sites.
* `error` is a common nonnegative absolute radius, applied independently to every site coordinate and mass. Zero selects a single input. The resulting position rectangles must stay disjoint and every possible mass must be positive.
* `boxes` lists 1 to 5,000 closed rectangles given by center x, center y, positive horizontal half-width and positive vertical half-width. These must be pairwise disjoint and avoid all possible sites.

All numeric fields are strings, for example `"1/3"`, `"-0.25"` or `"1e-7"`. The parser limits each number to 100 characters, exponent magnitude to 99 and files to 2 MB. Duplicated JSON keys are rejected. Precision, strict inequalities, these size caps and coverage resources can prevent certification of a true example.

## Relation to earlier work and provenance

The [proposers' guide](https://github.com/DelicateNorman/newtonian-balance-count/blob/6e4513a6da7c622ecfa8a33a6abc06d1b361681c/README.md) already supplies a rational minimum-ball checker, a separate interval audit and the minimum-count reduction. The added capabilities here are whole-plane exclusion, simultaneous certification over independent input intervals and a generic lower bound from either type of equilibrium. [The two-center submission](https://github.com/OpenRSI-Foundation/physics-commons/issues/10773) and [the aligned-ring submission](https://github.com/OpenRSI-Foundation/physics-commons/issues/12992) address restricted analytical upper bounds. The catalogue and issue checks were targeted. No exhaustive priority claim is made.

The [generator](generate.py) uses the polygon construction as inspiration, tries Newton iterations from a fixed grid, rounds candidates and tries several box widths. Use `python3 -B generate.py 3` for the triangle and argument 0 for the control. Floating search can miss roots. Only the distributed exact strings enter the independent verification step. No solver or external library is needed to check them.

OpenAI Codex (GPT-6) assisted with source review, derivation, generation, implementation, tests and writing. Source checks used the GitHub issue snapshot for #10275, #10773 and #12992, the pinned proposal README via GitHub CLI and the arXiv abstract via web search. The runs above used Python 3.9.6. See [the work log](log.md) and [test output](check_output.txt). No external review is claimed.
