# Exact tests for flat phase rays in dimension seven

Partial solution and verification tools for [PC-91673](https://github.com/OpenRSI-Foundation/physics-commons/issues/17837). The [new number-field obstruction](field.md) restricts algebraic solutions. The [earlier note](cyclotomic.md) treats phases of finite multiplicative order after dephasing. In particular, no 42 of the 43 rays can be simultaneously dephased to roots of unity. We have no 43-ray solution and no proof of unrestricted impossibility.

## Two different tests

* [screen.py](screen.py) can exclude a proposed **coefficient field** when given a monic integral minimal polynomial, or exclude identities modulo the entire input polynomial. Output with excluded set to false is inconclusive. See [field.md](field.md) for the exact scope. The program does not test irreducibility.
* [verify.py](verify.py) verifies an explicit **existence witness** by exact arithmetic. Production mode requires $d=7$, $n=43$. It checks all 301 unit conditions and 903 pairwise overlaps on a passing document. It does not rely on the number-field screen. A failed check rules out only that particular certificate.

Use Python 3.9+ with its standard library. In this directory run

    python3 -B screen.py '[900,0,-112,0,1]'
    python3 -B screen.py '[1681,0,-90,0,1]'
    python3 -B screen_test.py
    python3 -B verify.py --demo demo7.json
    python3 -OB test.py

To test an actual candidate use the following command without the demonstration flag.

    python3 -B verify.py candidate.json

## Exact format and soundness

A JSON object has exactly the keys shown in [demo2.json](demo2.json). Arrays of coefficients start with the constant term. The key polynomial specifies a monic integer polynomial $P$ of degree $m$ from 1 to 64. The four entries $[a,b,c,e]$ in interval specify $a/b<c/e$, with positive denominators and a strict sign change. Therefore $P$ has a real root $\alpha$ in that interval. The scale $D$ is a common positive integer. Each of the $n$ rows of states contains $d$ pairs of arrays $[A,B]$, each array of length at most $m$. The phase is
$$
z=(A(\alpha)+i B(\alpha))/D.
$$
An empty array is zero. Divide the whole vector by $\sqrt d$ for a normalized state. Input is limited to 1 MiB and each integer has at most 512 magnitude bits. Duplicate keys and boolean parameters are rejected.

All identities are checked by reducing the integer polynomials modulo $P$. Hence they hold at the **same** real root even when $P$ is reducible or the interval contains several roots. An equality holding only at one root may fail in this representation. A minimal polynomial avoids that issue. In the absence of size limits, the primitive element theorem and clearing denominators allow this representation for any finite list of real algebraic parts. Multiplying the primitive element by a suitable integer makes it integral. Its minimal polynomial is separable, so a rational sign bracket exists.

The verifier first checks $A^2+B^2=D^2$. In the tight case $n=r=d(d-1)+1$, it then checks the squared norm of each unscaled row inner product against $(d-1)D^4$. To see sufficiency, form the $n$ by $r$ matrix $H$ whose columns are one constant and all ordered off-diagonal phase ratios. Each diagonal entry of $HH^*$ is $r$. Each off-diagonal entry is
$$
\left|\sum_j z_{aj}\overline{z_{bj}}\right|^2-(d-1).
$$
Thus $HH^*=rI$. Since $H$ is square, its columns are orthogonal as well. Column orthogonality is exactly the moment identity of the proposal, with equal index pairs counted as multisets. The distinct rows cannot represent the same ray.

## Controls

Demonstration mode is separately labelled. It allows $2\le d\le7$ and $r\le n<2r$ with $n\le64$. For $n>r$ it checks the orthogonality of all columns $z_i z_j$ indexed by $i\le j$, including repeated indices. This gives the required moments directly and hence $H^*H=nI$. The projection $HH^*/n$ has diagonal $r/n>1/2$. Two coincident rays would give equal rows, producing a two-by-two principal block with eigenvalue $2r/n>1$, which is impossible for a projection.

The saved controls are [three rows in dimension two](demo2.json), [seven in dimension three](demo3.json), and [48 in dimension seven](demo7.json). The last uses the seven marks $0,1,3,15,20,38,42$ in [the original proposal](https://github.com/OpenRSI-Foundation/physics-commons/issues/17837), following the cyclic construction of [Iosue et al.](https://arxiv.org/abs/2311.13479). The generator in [test.py](test.py) can rewrite them with the flag --write. It exercises a rational non-torsion coordinate rotation, altered entries, invalid sign brackets, dimension changes and malformed input. The first 43 rows of the 48-row example fail the production overlap check. No example passes the production test in this package.

OpenAI Codex assisted with mathematics, code and testing.
