# Spacing concavity through 20 sites

[Physics Commons PC-91017](https://openrsi.foundation/openrsi-physics/commons/p/PC-091017/) concerns the current on a half-filled directed exclusion ring with two equally slow bonds. The question asks whether successive increases in separation give strictly diminishing current gains.

**Partial result.** For $2\le n\le10$ particles on $2n$ sites, $2\le d\le2n-2$ and every real $0<r<1$,

$$
 2J_{n,d}(r)-J_{n,d-1}(r)-J_{n,d+1}(r)>
 \frac{7}{20000}r(1-r)^2.
$$

This covers the entire rate interval on 14, 16, 18 and 20 sites in addition to the smaller cases. The method gives no conclusion for arbitrary sizes.

[Proof](PROOF.md) · [Reference bounds](reference.json) · [Local run output](check_output.txt) · [Work log](log.md)

## Scope and prior work

- [Zhang and Cui, #9112](https://github.com/OpenRSI-Foundation/physics-commons/issues/9112) prove the full interval through 12 sites and a small-rate bound for every size. The low-rate observable in this proof is equivalent to their [weighted identity, Eq. (2)](https://github.com/DelicateNorman/slow-bond-spacing/blob/93bc25773634f386a58cd24ec451ee2512190a51/proof.tex). We derive it by stationarity.
- [Kuang, #10256](https://github.com/OpenRSI-Foundation/physics-commons/issues/10256) and [Ma, #12441](https://github.com/OpenRSI-Foundation/physics-commons/issues/12441) address small rates for arbitrary sizes. Their bounds are used for context only. See the [Kuang note](https://github.com/fykuang02/open-problem/blob/11d973c9649c08559271ccb1d6b40acf7d7a0541/problems/PC-91017/README.md) and [Ma note](https://github.com/yuema137/physics-commons-tasks/blob/a499b39768b3ba28a96be020ffbca1ba362d1eee/results/pc-091017-spacing-cubic/spacing-cubic.md).
- Our finite computation uses a homogeneous Poisson identity to extract the double zero near rate one, then bounds corrected observables by Bernstein coefficients over four intervals. Floating point proposes vectors. The acceptance decisions use integer and rational arithmetic.

## Quick verification

From this directory use a Python 3.12 environment. The following commands need only the standard library, plus gzip for the example. Use fresh file paths for all outputs.

~~~sh
python3 -B -S test_rigor.py
gzip -c example_n2.jsonl > ring4.jsonl.gz
python3 -B -S audit.py 2 ring4.jsonl.gz
python3 -B -S independent.py 2 ring4.jsonl.gz
~~~

The tests include small exact stationary systems, interval evaluations and malformed certificates. The example is the full four-site certificate. It exercises both readers.

## Full reproduction

We used Python 3.12.14, NumPy 2.3.5 and SciPy 1.16.3 on macOS arm64 for discovery. In a fresh virtual environment run the following. The first argument of each script is the **particle count**.

~~~sh
set -e
python3 -m pip install -r requirements.txt
export OPENBLAS_NUM_THREADS=1
export VECLIB_MAXIMUM_THREADS=1
for n in 2 3 4 5 6 7 8 9 10
do
    python3 -B generate.py "$n" --save "n$n.jsonl.gz"
    python3 -B -S independent.py "$n" "n$n.jsonl.gz"
done
python3 -B -S audit.py 10 n10.jsonl.gz
~~~

The generator verifies each certificate as it is constructed and refuses to overwrite an existing file. The last command demonstrates a separate replay of the largest certificate with the first verifier. Without the save option the generator still checks the vectors in memory. The 20-site case enumerates 184,756 configurations and took several minutes locally. Allow about 1 GiB of free disk for the compressed files and additional memory for the computation. Large certificates are regenerated from source.

A successful verification requires exit code zero and the PASS line for the requested size. The reported margins bound the **transformed** spacing differences in §1 of the proof. The table lists their floors in units of $10^{-8}$, in increasing panel and spacing order. Different numerical libraries may produce other valid certificates. A failure to find one is inconclusive. Neither verifier reads the reference table.

## Audit guide

1. [generate.py](generate.py) uses three rounds of residual correction for the homogeneous solves. It fits a degree-eight control polynomial to approximate solutions at nine interior Chebyshev nodes on each panel. All of these choices may be treated as untrusted.
2. [audit.py](audit.py) and [rigor.py](rigor.py) enumerate configurations and check the residual bounds and Bernstein inequalities using Python integers and fractions. The graph is rebuilt in a standalone replay. Both thresholds are tested before rounding for display.
3. [independent.py](independent.py) implements the same proof separately. It enumerates descending binary words, groups moves by bond, counts weighted slow moves directly and checks ordinary coefficients after the rational substitution in §4. It has no imports from the first implementation.

The witness format is gzip-compressed JSON Lines. Each line is an array of $N=\binom{2n}{n}$ integers followed by a newline. States are indexed by the lexicographic order of their occupied-site tuples. Site labels start at zero. The reader limits each line to $80N+3$ bytes. The $1+n+36n$ rows have the following order.

- One $U$, then $V_d$ for $d=1,\ldots,n$, at scale $10^{26}$.
- For each panel in increasing rate order and each $d=1,\ldots,n$, nine control vectors in increasing index order at scale $10^{12}$.

The question is subject to expert review. The local programs check this particular proof. OpenAI Codex (GPT-6) and subagents assisted with derivations, software, separate implementations, tests and writing. All local reviews occurred in this AI-assisted workflow.
