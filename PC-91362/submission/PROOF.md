# No MUB-balanced state for the standard six bases in dimension five

Computer-assisted partial result for [PC-91362](https://openrsi.foundation/openrsi-physics/commons/p/PC-091362/). The proof treats the prime 5. It leaves the remaining primes congruent to 1 modulo 4 open. See the [work log](../log.md) for the role of AI and the [replay](REPLAY.md) for a separate verification.

## 1. Reducing to quadratic equations

**Claim.** No pure state has the same multiset of measurement probabilities in all six specified bases of $\mathbb C^5$.

Index the bases by $d=0,1,\ldots,5$, with $d=0$ computational and $d=m+1$ for $m\in\mathbb F_5$. With $\omega=e^{2\pi i/5}$, the latter bases consist of the vectors with coordinates
$$
 b_{m,j}(x)=5^{-1/2}\omega^{m x^2+jx},\qquad x,j\in\mathbb F_5.
$$
Let $Q=(Q_0,\ldots,Q_4)$ be the probability list in the computational basis. Balance means that for each basis $d$ there is a permutation $q_d$ sending each label $a$ to an outcome with probability $Q_a$. Take $q_0$ to be the identity. This convention remains possible with any degeneracies or zeros. We must check $120^5$ tuples. No symmetry of the state is assumed.

Let $\rho$ be its density matrix. For a fixed tuple form the matrix of homogeneous linear forms
$$
 R_{xx}=5Q_x,\qquad
 R_{xy}=\sum_{m=0}^4\sum_{a=0}^4 Q_a
 \omega^{m(x^2-y^2)+q_{m+1}(a)(x-y)},\qquad x\ne y. \tag{1}
$$
Then $R=5\rho$. Indeed substitute the measured probabilities
$$
 P_{m,j}=5^{-1}\sum_{u,v}\rho_{uv}\omega^{-m(u^2-v^2)-j(u-v)}
$$
for $Q_a$ at $j=q_{m+1}(a)$. Orthogonality of characters in $m,j$ forces $u-v=x-y$ and $u^2-v^2=x^2-y^2$, which for $x\ne y$ imply $u=x,v=y$. Both character sums contribute a factor five.

All $100$ two-row, two-column minors of (1) must vanish because a pure state has rank one. Expand each as a linear form in the fifteen monomials $Q_a Q_b$ for $0\le a\le b<5$. Denote the $100$ by $15$ coefficient matrix by $L(q)$. If it has full column rank, the equations imply $Q_a^2=0$ for all $a$, contradicting normalization. We need no inequalities and no tolerance on the probabilities.

For any fixed tuple, $L(q)$ has entries in $\mathbb Z[\omega]$. Both
$$
 \omega\longmapsto 3\pmod {11},\qquad
 \omega\longmapsto 10\pmod {41}
$$
define ring maps since both residues have order five and satisfy $1+z+z^2+z^3+z^4=0$. Rank 15 after either reduction implies rank 15 over $\mathbb C$ by a nonzero determinant. This reduction concerns coefficients alone. The unknown probabilities may be arbitrary real numbers.

## 2. Permutations that preserve realizability

The five transformations below permute the thirty one-dimensional measurement rays. They preserve the possibility of realizing a tuple by a pure state. We write $(\infty,j)$ for the computational ray and $(m,j)$ for a finite basis ray.

| Transformation of the state | Computational outcome | Finite outcome |
|---|---|---|
| $f(x)\mapsto f(x-1)$ | $(\infty,j+1)$ | $(m,j-2m)$ |
| $f(x)\mapsto\omega^x f(x)$ | $(\infty,j)$ | $(m,j+1)$ |
| $f(x)\mapsto\omega^{x^2}f(x)$ | $(\infty,j)$ | $(m+1,j)$ |
| $f\mapsto\overline f$ | $(\infty,j)$ | $(-m,-j)$ |
| $f\mapsto5^{-1/2}\sum_x f(x)\omega^{-xy}$ | $(0,-j)$ | $(\infty,j)$ if $m=0$, otherwise $(1/m,j/(2m))$ |

For the Fourier row with $m\ne0$ complete the square in $mx^2+(j-y)x$. The $y$-dependent phase is $-y^2/(4m)+jy/(2m)$ up to a constant. Here $-1/4=1$ in $\mathbb F_5$. The remaining Gauss sum is independent of $y$ and cannot vanish by unitarity. The other rows follow by substitution.

The program closes these five permutations under composition, obtaining exactly 6,000 distinct permutations of the thirty rays. No order formula for a Clifford group is needed. For a group element $g$, let $s_d$ be the source basis for destination $d$, and $a_d$ its permutation of outcomes to that destination. Before normalizing labels, the new tuple is $a_d q_{s_d}$. Relabeling the common list to make the computational permutation the identity gives
$$
 (g\cdot q)_d=a_d q_{s_d}(a_0 q_{s_0})^{-1}. \tag{2}
$$
This is a group action. A common right composition commutes with applying a transformation before normalization. Whenever $q$ has a realizing state, so does every tuple in its orbit. Thus only one representative of each orbit needs the rank test.

## 3. Exhaustion and a second coverage check

The common [enumerator](five.cpp) uses permutations in lexicographic order with ranks $0,\ldots,119$. Its array `q` stores permutation ranks. It enumerates $q_1,\ldots,q_5$ recursively, with $q_0$ fixed at rank zero.

For an ordered source pair $i=s_0$, $j=s_1$ put $t=q_j q_i^{-1}$. By (2) the first nontrivial permutation of the image is $a_1 t a_0^{-1}$. For each pair and $t$, precompute its least rank over that pair and all group elements attaining it. The code calls these arrays `mp` and `ties`. Once both sources are assigned, a smaller minimum than the current $q_1$ excludes the prefix. When the minimum agrees, a transformed prefix may be compared with the current prefix only up to the first unavailable source or the first unequal entry. The program prunes only if the transformed prefix is smaller. No completion of a discarded prefix can be lexicographically minimal.

At a complete tuple the same comparison is made for all tied group elements and all remaining entries. Any smaller image rejects the tuple. Otherwise count the elements that fix it, obtaining its stabilizer size $s$. Every representative contributes $6000/s$ tuples. The exact sum over representatives is
$$
 24\,883\,200\,000=120^5.
$$
This supplies a second check on the prefix pruning. Complete accepted tuples are lexicographic minima, so two different ones cannot be from the same orbit. The partial recursion uses only integer lookups and permutation comparisons.

## 4. Two rank implementations

* The [portable implementation](rank41.inc) uses ordinary integers modulo 41. The powers of 10 are $1,10,18,16,37$. Each ordered product of two coefficients contributes to the column indexed by the corresponding unordered pair. Gaussian elimination keeps an unnormalized first row for each pivot column. Each raw entry has magnitude at most $2\cdot40^2$. The working entries receive at most 14 nonnegative increments bounded by $40^2$, and $2\cdot41^2$ is added when reducing a possibly negative value. These quantities fit in a signed 32-bit integer.
* The [second implementation](rank.inc) uses sixteen-lane unsigned byte arithmetic modulo 11, with one padding lane. For two linear forms with coefficients $u_a,v_a$ the product uses $u_a v_b+v_a u_b$ on each pair $a\le b$. This doubles the diagonal columns only, which preserves rank. The largest product sum is 200, the unreduced linear coefficients are at most 50 and an elimination update is at most 110. Thus no byte wraparound is used. This version normalizes pivot rows and uses a different order of minors and columns.

Both stop the rank test for each representative as soon as it reaches rank 15. The final assertions will fail if any orbit is unresolved. They share the tuple enumerator, including the generator formulas. A separate proof of coverage appears in [the replay](REPLAY.md).

## 5. Result and scope

Run `bash check.sh` from the [package directory](../README.md). The [recorded output](../check_output.txt) gives the following totals for the common enumerator with either rank implementation.

| Computation | Result |
|---|---:|
| Depths 1 through 5, surviving prefixes before the final comparison | 4, 38, 1659, 92868, 9616770 |
| Orbit representatives | 4,147,602 |
| Sum of orbit sizes | 24,883,200,000 |
| Representatives of rank 15 | 4,147,602 |
| Representatives of lower rank | 0 |

The [separate replay](REPLAY.md) verifies the count by the orbit-counting formula, checks every representative against the affine action, and obtains rank 15 for each by evaluating the minors modulo 31. The two proofs of coverage and three rank calculations give the same exclusion. Indeed, a balanced state would yield a tuple that could be moved to a surviving representative. At that representative every quadratic monomial in its probability list would vanish, an impossibility.

[Huai-Ming Yu's proposal](https://github.com/OpenRSI-Foundation/physics-commons/issues/13227) gives numerical evidence at $p=5$ and rules out a transitive symmetry of any putative balanced state for the primes in question. The computation here places no symmetry restriction on the state. The transformations only identify equivalent assignments of outcomes. For background, [Amburg et al., §I](https://arxiv.org/pdf/1407.4074#page=4) discuss the unresolved congruence class, and [Andersson et al., §7](https://arxiv.org/pdf/1412.8181#page=18) discuss the specific case of dimension five. This proof makes no claim of priority.
