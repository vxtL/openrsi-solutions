# A residue obstruction for algebraic phase designs in dimension seven

Partial result for [PC-91673](https://github.com/OpenRSI-Foundation/physics-commons/issues/17837). This complements our [root-of-unity obstruction](cyclotomic.md). It also applies to algebraic phase entries of infinite multiplicative order.

Take flat phase rows $z_a=(z_{aj})_{j=1}^7$ with $|z_{aj}|=1$ and
$$
\left|\sum_j z_{aj}\overline{z_{bj}}\right|^2=6\quad(a\ne b).
$$
These are exactly the off-diagonal conditions for the proposed 43-ray design. Row and column phase changes preserve the condition. In particular, one can set the first row and column to ones before choosing a coefficient field.

**Local obstruction.** Suppose all real and imaginary parts belong to a number field $F\subset\mathbb R$. If some prime of $F$ over $3$ has odd residue degree, then there are at most **seven** rows.

**Proof.** At that prime take the normalized valuation $v$ and residue field $\kappa$ of cardinality $3^f$, with $f$ odd. Here $-1$ is not a square, since $3^f-1$ is not divisible by four. Each coordinate $a+ib$ satisfies $a^2+b^2=1$. If either valuation were negative, the two would be equal and negative by the nonarchimedean triangle inequality. Dividing by $b^2$ and reducing would give $(a/b)^2=-1$ in $\kappa$. Thus both parts are integral at this prime. Reduce the coordinates in $\kappa[i]$, which is a field with involution $i\mapsto-i$. For the phase matrix $Z$, every off-diagonal entry of $ZZ^*$ has norm $6$ before reduction and norm zero afterwards. A field element with zero norm is zero. The diagonal entries reduce to $7=1$. The reduced product is the identity, whose rank is at most seven because the matrix $Z$ has seven columns. This proves the bound. No claim of sharpness is made.

**Degree consequence.** If there are at least 42 rows, then $\sqrt{43}\in F$ and $4$ divides $[F:\mathbb Q]$.

For completeness choose 42 rows and let $C$ be the $42$ by $42$ matrix of their ordered ratios $z_{aj}/z_{ak}$ with $j\ne k$. Then
$$
CC^*=43I-\mathbf 1\mathbf 1^*,\qquad |\det C|^2=43^{41}.
$$
Indeed each diagonal entry is 42 and each off-diagonal entry is $6-7=-1$. Conjugating $C$ exchanges 21 pairs of columns, so $\det C$ is purely imaginary. Its imaginary part belongs to $F$ and its absolute value is $43^{20}\sqrt{43}$. This proves the first assertion.

In $E=\mathbb Q(\sqrt{43})$ the prime 3 splits with residue fields of size 3, since the ring of integers is $\mathbb Z[\sqrt{43}]$ and $X^2-43$ has two distinct linear factors modulo 3. Fix either prime $\mathfrak p$ over 3. By the local obstruction, every residue degree in $F$ above this prime is even. By the [fundamental identity for extensions of number fields](https://stacks.math.columbia.edu/tag/09E8),
$$
[F:E]=\sum_{\mathfrak P\mid\mathfrak p}e(\mathfrak P/\mathfrak p) f(\mathfrak P/\mathfrak p),
$$
which is even. Multiplying by $[E:\mathbb Q]=2$ gives the claim.

## Filtering defining polynomials

Let $P$ be a monic integer polynomial. Consider either of the following specifications.

1. $P$ is the minimal polynomial of a real algebraic integer generating a field $F$ that contains all real and imaginary parts of a 43-row solution.
2. All identities for the 43 rows hold in the [companion verifier](README.md) modulo $P$, even if $P$ is reducible.

In both cases the degree of $P$ must be divisible by four. In addition, **each odd-degree irreducible factor of $P\bmod 3$ must have even multiplicity**.

For the second specification, pass to any rational irreducible factor $g$ of $P$. Set $K=\mathbb Q[X]/(g)$ and work in the algebra $K[J]/(J^2+1)$ with involution $J\mapsto-J$ fixing $K$. The unit and norm identities descend to this algebra after dividing through by the nonzero scale. At a prime of $K$ over 3 of odd residue degree the same integrality and rank proof works, since the reduced algebra is a field. The determinant argument works even when the characteristic-zero algebra splits. Its two basis elements are $1,J$, so the anti-invariant determinant is $Jb$ for $b\in K$, and $b^2=43^{41}$. Thus $K$ contains a copy of $\mathbb Q(\sqrt{43})$ and $4\mid [K:\mathbb Q]$. This applies to each factor, including factors without real roots.

For the modular claim it suffices by multiplication to treat a monic irreducible factor $g$ with algebraic integer generator $\alpha$. Multiplication by $\alpha$ on the ring of integers of $K$ has characteristic polynomial $g$, by passage to a rational basis. Reduce this integral linear map modulo 3. By factoring the ideal $(3)$ and taking the Chinese remainder decomposition, each prime $\mathfrak P$ above 3 contributes $e_{\mathfrak P}$ successive quotients of the powers of $\mathfrak P$. Each quotient is one-dimensional over its residue field, as is clear upon localization at the discrete valuation ring. There the action is multiplication by the residue of $\alpha$. If its minimal polynomial over $\mathbb F_3$ has degree $s$, its characteristic polynomial on that quotient is this minimal polynomial raised to $f_{\mathfrak P}/s$. For odd $s$ the exponent is even by the local obstruction. Multiplication of the characteristic polynomials proves the claim. This argument does not require the generator to give an integral basis.

The [screen](screen.py) tests the total degree and modular multiplicities only. It does not factor over the rationals. For example, $(X^2-1)^2$ passes those two tests even though it has rational linear factors. For each odd $r\le\deg P$, the monic gcd of the reduction with $X^{3^r}-X$ collects one copy of every irreducible factor whose degree divides $r$, since that polynomial has precisely the elements of the field of size $3^r$ as simple roots. Divide out two copies of this gcd at once. A nonzero remainder certifies an odd multiplicity. Otherwise repeat with the common factors still present. Taking $r=s$ finds every violation. The [independent test](screen_test.py) instead constructs every monic degree-four and degree-eight polynomial over $\mathbb F_3$ by unique factorization and compares the answers.

For example the generator $\sqrt{43}+\sqrt{13}$ has minimal polynomial $X^4-112X^2+900$. Its reduction has simple linear factors, excluding this field even though its degree is four and it contains $\sqrt{43}$. For $\sqrt{43}+\sqrt2$ the polynomial $X^4-90X^2+1681$ passes the filter, leaving the field undecided. Both generators have four distinct conjugates obtained by independent sign changes. Rejection of a reducible defining polynomial under specification 2 concerns only identities modulo the **whole polynomial**. A pointwise construction at just one root must be assessed using its own minimal polynomial. No unrestricted nonexistence follows.

OpenAI Codex assisted in derivation and checking. 1 January 2027.
