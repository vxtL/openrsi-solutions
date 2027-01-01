# A cyclotomic obstruction for 43 flat rays in dimension seven

Partial solution to [PC-91673](https://github.com/OpenRSI-Foundation/physics-commons/issues/17837). The unrestricted complex case remains open.

## Statement

Call a family of flat rays **commensurate** if, after multiplying rows and coordinates by unit scalars, all entries of the unnormalized phase matrix are roots of unity. Equivalently, all cross ratios $z_{ai} z_{bj}/(z_{aj} z_{bi})$ within the family are roots of unity. For sufficiency, make one row and one column all ones. No common order needs to be specified.

**Theorem.** Among flat unit vectors in $\mathbb C^7$ with pairwise squared overlaps $6/49$, at most 41 can belong to a single commensurate family. In particular, no choice of 43 phase rays from any finite group of roots of unity realizes the design, even with one arbitrary exceptional ray and without any closure condition on the set of rays.

The subgroup exclusion for the minimal design in dimension seven is discussed by Iosue, Mooney, Ehrenberg and Gorshkov [1, Corollary 3.7 and §5]. Here only the individual entries after dephasing need have finite multiplicative order. The upper bound of 41 is a necessary condition. No claim of attainability at 41 is made.

## Proof

For a phase row $z$ define
$$
h(z)=\big(1,(z_i/z_j)_{i\ne j}\big)\in\mathbb C^{43}.
$$
For two rows $z,w$, the ordinary Hermitian row product equals
$$
h(z)h(w)^*=1+\sum_{i\ne j}(z_i/w_i)/(z_j/w_j)
=\left|\sum_i z_i/w_i\right|^2-6.
$$
For 43 rows the design equations are exactly column orthogonality with squared norms 43, since the constant represents all diagonal ratios. This square matrix then has orthogonal rows as in the question. We prove impossibility already for 42 such orthogonal rows from a commensurate family.

### 1. A difference obstruction

There are no seven residues $s_i$ modulo 43 whose 42 ordered differences off the diagonal give all nonzero residues once. Indeed, for such residues and any nontrivial 43rd root $x$ in an algebraic closure of $\mathbb F_2$, the polynomial $D(X)=\sum_i X^{s_i}$ with representatives in $[0,42]$ would satisfy
$$
D(x)D(x^{-1})=7+\sum_{t=1}^{42}x^t=6=0\quad\text{in characteristic two}.
$$
As $2^7\equiv-1\pmod {43}$, the second factor equals $D(x)^{128}$. Thus $D$ vanishes at all 42 nontrivial roots. They are distinct because 43 is odd. The only nonzero polynomial over $\mathbb F_2$ of degree at most 42 with those roots is $1+X+\cdots+X^{42}$. The differences force the marks to be distinct, so $D$ has exactly seven terms. This is impossible.

### 2. Removing the 43-primary component simultaneously

Suppose 42 such rows exist. Dephase them and take a common order $43^e m$ with $43\nmid m$. Write $K=\mathbb Q(\zeta_m)$. If $e>0$, choose a primitive $43^e$th root $\xi$ and factor each entry uniquely as $z_{ai}=\eta_{ai}\xi^{t_{ai}}$ with $\eta_{ai}^m=1$.

For two distinct rows, put $r_i=t_{ai}-t_{bi}$. Collect the 43 summands of the row product (including the constant) by the exponent of $\xi$ modulo $43^e$. This gives a polynomial $P(X)\in K[X]$ of degree less than $43^e$, with $P(\xi)=0$. In particular $P(1)$ is the row product after replacing all $z_{ai}$ by $\eta_{ai}$.

Write $b=43^{e-1}$. The minimal polynomial of $\xi$ over $K$ is
$$
\Phi_{43^e}(X)=\sum_{j=0}^{42} X^{jb}.
$$
Indeed $K(\xi)=\mathbb Q(\zeta_{43^e m})$, and the relative degree is $42b$ by the cyclotomic degree formula and coprimality. Therefore $P=\Phi_{43^e}Q$ with $Q=0$ or $\deg Q<b$.

If $Q$ has even one nonzero coefficient, $P$ has at least 43 nonzero coefficients, since the shifted copies of $Q$ have disjoint supports. There were exactly 43 summands before collection. Thus each exponent in the support occurs exactly once. The constant summand ensures that the support contains zero, so the support is precisely $0,b,\dots,42b$. All differences $r_i-r_j$ are multiples of $b$ modulo $43^e$ and the 42 off-diagonal differences are exactly the nonzero multiples. The residues $s_i=(r_i-r_1)/b\bmod 43$ contradict step 1.

Consequently $P$ vanishes identically for every pair. Evaluating at 1 preserves all row orthogonalities. This evaluation uses a zero polynomial for each pair, without postulating a field homomorphism sending $\xi$ to 1. If $e=0$, use the original dephased rows directly.

The zero-sum lemma in [3, Lemma 1.2] provides another route to this step by repeatedly raising all phases to the 43rd power. The alternative in which the powers are identical would force all summands at that iteration to be 43rd roots since one summand is one. A vanishing sum of exactly 43 such roots contains each once, by the cyclotomic polynomial. This is ruled out by step 1. The direct argument above handles all powers at once.

### 3. An obstruction over the reduced field

Delete the constant column of the 42 ratio rows to get a square matrix $C$ over $K$. Orthogonality before deletion gives
$$
CC^*=43I-\mathbf1\mathbf1^*,\qquad |\det C|^2=43^{41}.
$$
Indeed the eigenvalue in the all-ones direction is one and the other 41 eigenvalues are 43. Conjugation exchanges the 21 pairs of opposite ratio columns. Thus $\overline{\det C}=-\det C$ and
$$
\left(\frac{\det C}{43^{20}}\right)^2=-43.
$$
Applied before removing the 43-primary component, this reasoning also shows that the field generated by all cross ratios of **any** such 42 rays must contain a square root of $-43$. To see this, dephase first. The entries are then cross ratios and their inverses, even when the phases have infinite order.

But $K$ cannot contain a square root of $-43$. For an elementary verification, let $\omega$ be a primitive 43rd root, let $\chi$ be the quadratic character modulo 43 with $\chi(0)=0$, and put $G=\sum_t\chi(t)\omega^t$. We have $\overline G=-G$, and
$$
|G|^2=\sum_{v\ne0}\chi(v)\sum_{y\ne0}\omega^{(v-1)y}=43
$$
by substituting $t=vy$ in the double sum. Hence $G^2=-43$. Coprimality supplies a cyclotomic automorphism fixing $\zeta_m$ and sending $\omega$ to $\omega^{-1}$ by the Chinese remainder theorem. It interchanges $G$ and $-G$ and fixes neither square root. This contradicts the determinant identity and proves the theorem.

## Scope and sources

The proof leaves open families for which every subset of 42 rays contains a cross ratio of infinite multiplicative order. Even algebraic numbers of modulus one can have infinite order. Neither a group assumption nor a numerical search over a bounded alphabet occurs in the proof.

1. J. T. Iosue, T. C. Mooney, A. Ehrenberg and A. V. Gorshkov, [Projective toric designs, quantum state designs, and mutually unbiased bases](https://arxiv.org/pdf/2311.13479#page=16), Quantum 8, 1546 (2024), §5.
2. [Physics Commons proposal #17837](https://github.com/OpenRSI-Foundation/physics-commons/issues/17837), by hmyuuu. The square ratio matrix equivalence and the stated target overlap are from the proposal.

3. Teo B and Chat GPT, [On Fourier and Hadamard matrices of prime order](https://hexagonmath.org/pdf/2611.00221v1#page=3), preprint, Lemma 1.2. This alternative lemma was identified during independent review.

OpenAI Codex assisted with the proof, literature search, exposition and checks.
