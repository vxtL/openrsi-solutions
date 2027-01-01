# The Aldous–Caputo gap equality for shuffles with laminar complements

**Theorem.** In [PC-91616, #15870](https://github.com/OpenRSI-Foundation/physics-commons/issues/15870) ([acceptance](https://github.com/OpenRSI-Foundation/physics-commons/issues/15870#issuecomment-8250914598)), assume that the sets of sites **left untouched** by the updates are laminar. That is, for any two such sets either one contains the other or they are disjoint. Then $\gamma(L)=\gamma(K)$ for all positive rates under the connectivity hypothesis of the question.

For example, split $3m$ sites into three groups of size $m\ge3$ and shuffle any two whole groups together at arbitrary positive rates. More generally include all updates that omit individual nodes of any hierarchy of groups, including their subgroups, provided each update still acts on at least two sites. The three-group example has empty common core, no private vertex, and every update leaves $m$ sites untouched. It falls outside the common-core and special families in [1, Theorem 1.3 and §7].

The [special-cases proof, Theorem 2](https://github.com/estirner/caputo-special-cases/blob/301326ac2723a9a46c6c2c117519559ecfbe9e71/PROOF.md) already gives equality for pairwise disjoint omitted sets, including the three-group example. The extension here allows arbitrary nesting as well. For example, keep all three blocks and also shuffle the complement of any nonempty proper subset of the first group. A vertex in that subset is now missed by two blocks. The proof below uses inclusion as well as disjointness in a simultaneous tensor comparison.

## Projections and the target inequality

Let $V=[n]$ and let $\pi:V\to[n]$ be the assignment of labels to sites, with uniform law. Write $S=V\setminus B$ and $w_S$ for the rate of that update. Work throughout on mean-zero spaces. The shuffle projection $P_S$ is conditional expectation given the **ordered assignments** on $S$. For the tagged chain $p_S$ acts on the mean-zero functions on $V$ by averaging outside $S$ and leaving the entries in $S$ unchanged. Set
$$
 M=\sum_S w_S P_S,\qquad M_1=\sum_S w_S p_S,\qquad W=\sum_S w_S.
$$
The gaps are $W-\|M\|$ and $W-\|M_1\|$ since these are sums of positive projections and the chains are irreducible. The space of functions of a single label's position gives $\|M\|\ge\|M_1\|$. We prove the reverse. An empty $S$ gives zero in both sums on mean-zero spaces and can be dropped from the norm comparison.

## 1. Splitting off unordered label sets

Let $\mathcal H$ be the span of all centered functions of individual **unordered** label sets $\pi(S)$ for the given family. If $S\subseteq T$, then $P_T$ fixes functions of $\pi(S)$. If $T\subset S$, then given the assignments on $T$ the remaining labels in $\pi(S)$ are sampled uniformly from the other labels. If $S\cap T=\varnothing$, the whole set $\pi(S)$ is sampled from those other labels. In the last two cases the result is a function of $\pi(T)$. Thus $\mathcal H$ and its orthogonal complement reduce every projection.

For disjoint $S,T$, even $P_T P_S$ applied to a general function is a function of $\pi(T)$, because the ordered assignments on $S$ are sampled uniformly without replacement outside $\pi(T)$. Hence $P_TP_S=0$ on $\mathcal H^\perp$. For nested sets the projections commute by conditional expectation. All the restricted projections on $\mathcal H^\perp$ therefore commute, and on any simultaneous eigenvector those acting as the identity form a chain. If this chain is nonempty, pick a site in its smallest set. Its centered indicator is fixed by all the corresponding $p_S$, bounding the chain's total rate by $\|M_1\|$ via the Rayleigh quotient. The empty chain costs zero. This proves the desired bound on $\mathcal H^\perp$.

## 2. Harmonics on unordered subsets

Here are details of the elementary subset decomposition used on $\mathcal H$. Let $\mathcal V_s$ be functions on the $s$-subsets of labels, with counting inner product for now. Define the incidence sum
$$
 (U_s f)(A)=\sum_{x\in A} f(A\setminus\{x\}),\qquad |A|=s+1,
 \qquad D_{s+1}=U_s^* .
$$
Use $D_0=0$. Direct counting gives
$D_{s+1}U_s-U_{s-1}D_s=(n-2s)I$, with the second term zero at $s=0$. Thus $U_s$ is injective below the midpoint. For $0\le r\le n/2$, take a counting-orthonormal basis of $\ker D_r$. For each basis vector $h$ define
$$
 F_s^h(A)=\sum_{J\subseteq A,\ |J|=r}h(J).
$$
For $s\ge r$, this is the repeated upward incidence sum divided by $(s-r)!$. The commutation rule, or counting extensions of each $r$-set, gives
$$
 U_{s-1}F_{s-1}^h=(s-r)F_s^h,\qquad
 D_s F_s^h=(n-s-r+1)F_{s-1}^h\quad (s>r).
$$
Moving the upward sums to the other side of inner products proves orthogonality across different basis vectors, including different $r$ since a harmonic is orthogonal to the image from the preceding level. For the uniform probability norm this gives
$$
 \|F_s^h\|_{\rm prob}^2=\binom{n-2r}{s-r}\big/\binom ns=:a_{s,r}^2
 \qquad(r\le s\le n-r).
$$
In fact the counting norm squared starts at one and has successive ratio $(n-s-r+1)/(s-r)$. The functions vanish outside the indicated interval. Also
$$
 F_{n-s}^h(A^c)=(-1)^r F_s^h(A).
$$
To see this, expand the indicator of $J\cap A=\varnothing$ by inclusion-exclusion. Sums over $J$ containing any specified proper subset of size less than $r$ vanish by iterating $D$. Finally $\dim\ker D_r=\binom nr-\binom n{r-1}$ by injectivity below the midpoint, with $\binom n{-1}=0$. Summing up to $\min(s,n-s)$ gives $\binom ns$, so the decomposition spans.

Fix $r\ge1$ and a basis vector $h$ at level $r$. Call a set $S$ active if $r\le s=|S|\le n-r$ and put $v_S=F_s^h(\pi(S))/a_{s,r}$ for active sets. For $T$ active, $P_Tv_S=v_S$ if $S\subseteq T$. In either other laminar case,
$$
 P_Tv_S=\rho_{ST}v_T,\qquad \rho_{ST}=\langle v_S,v_T\rangle.
$$
Indeed averaging over supersets or subsets is repeated normalized incidence summation, and averaging over disjoint sets first averages over subsets of the complement and then uses the complement identity. The formulas show both that the spans for different $h,r$ are mutually orthogonal and that each span is invariant. If $|T|<r$ then $P_Tv_S=0$ by the same averaging formulas. If $|T|>n-r$ then every active $S$ lies in $T$ by laminarity and cardinality, so $P_T$ acts as the identity.

For $s\le t$ and $S\subseteq T$, a uniform $s$-subset of $\pi(T)$ contains any given $r$-subset with probability $\binom sr/\binom tr$. Consequently
$$
 \rho_{ST}=\frac{\binom sr}{\binom tr}\frac{a_{t,r}}{a_{s,r}}
 =\prod_{\ell=0}^{r-1}\sqrt{\frac{(s-\ell)(n-t-\ell)}{(t-\ell)(n-s-\ell)}} .
$$
For disjoint $S,T$, use $S\subset T^c$ and the complement identity to get
$$
 \rho_{ST}=\prod_{\ell=0}^{r-1}
 \left(-\sqrt{\frac{(s-\ell)(t-\ell)}{(n-t-\ell)(n-s-\ell)}}\right).
$$

## 3. A simultaneous tensor comparison

For each $\ell=0,\ldots,r-1$, realize the same inclusion and disjointness relations on the active sets in a universe of $n-2\ell$ sites by giving $S$ exactly $s-\ell$ sites. At $\ell=0$ keep the original sets. Such a realization exists. The maximal proper children of each node fit in their parent because their sizes lose at least as much in total as the parent does whenever there is a child. At the top two or more roots lose at least $2\ell$ sites combined, and a single root fits because $s\le n-r$. Recursively assign disjoint children inside their parent. All assigned sizes are positive and strictly below the size of the universe.

Let $u_S^{(\ell)}$ denote the normalized centered indicator of the assigned set and $p_S^{(\ell)}$ the projection averaging outside it. For nested and disjoint sets the inner product of centered unit indicators is exactly the corresponding single factor in the two products above, by subtracting the product of the means. Hence
$$
 v_S\longmapsto \bigotimes_{\ell=0}^{r-1} u_S^{(\ell)}
$$
extends to an isometry of the span, even when its generators are dependent. The map intertwines $P_T$ for active $T$ with the restriction of $\bigotimes_\ell p_T^{(\ell)}$. In each factor the projection fixes the indicator when $S\subseteq T$. Otherwise it sends it to its inner product with $u_T^{(\ell)}$ times $u_T^{(\ell)}$, because it becomes constant on each of $T$ and its complement. Multiplication recovers exactly the coefficients above.

The tensor projection is dominated in quadratic form by $p_T^{(0)}\otimes I=p_T\otimes I$. Inactive $T$ with $|T|<r$ acts as zero. If $|T|>n-r$, then $p_T\otimes I$ is the identity on the embedded span because all its first-factor indicators come from subsets of $T$. Thus on this span $M$ is bounded in quadratic form by $M_1\otimes I$. Its norm is at most $\|M_1\|$. Taking all $r,h$ and applying Section 1 proves the theorem.

## Comparison with two sufficient tests

Take the three groups $A,B,C$ of size $m\ge 3$ above. Use rates $1,1,1/10$ on $A\cup B$, $A\cup C$, $B\cup C$, respectively. Also fix a nonempty proper subset $A'\subset A$ and add an update on $V\setminus A'$ at rate $1/10$. The complements are laminar but no longer pairwise disjoint. The original three blocks omit $m\ge3$ vertices each, so the large-hyperedge hypothesis in Theorem 3 of the special-cases proof does not hold either.

* The [ordered-site condition of #16081](https://github.com/OpenRSI-Foundation/physics-commons/issues/16081) would need a cover $x\lessdot y$ crossing groups, since the undirected cover graph must be connected. Name the groups of $x,y$ as $X,Y$ and the third as $Z$. In the test for this cover, choose the set $(X\setminus\{x\})\cup Z$. Adding $x$ gives a block of positive rate and adding $y$ gives a missing block. The additional update has more than $2m$ sites, so it cannot affect this comparison. Hence $z<y$ for every $z\in Z$. Using $(Y\setminus\{y\})\cup Z$ instead gives $x<z$ for every such $z$, contradicting the cover.
* In [the pair-deficit condition of #16228](https://github.com/OpenRSI-Foundation/physics-commons/issues/16228) the pair weights between $B$ and $C$ equal $d_0=1/[10(2m-1)]+1/[10(3m-|A'|-1)]\le 1/[5(2m-1)]$. For a trial parameter $a>0$ the largest deficit Laplacian eigenvalue is therefore at least $2m(a-d_0)_+$, by testing the vector equal to $1$ on $B$, $-1$ on $C$ and zero on $A$. With $n=3m$, the left side of that test is at most
$$
 (3m-1)\big(a-\tfrac43(a-d_0)_+\big)\le(3m-1)d_0<1/2.
$$
The tagged gap is at least $1/2$ even after dropping both rate-$1/10$ updates. Indeed, the two unit-rate blocks act on group-constant functions by the three-vertex star Laplacian with edge weights $1/2$, in the sign convention of the negative generator. On the fluctuations within each group the negative generator is scalar with value two on $A$ and one on $B,C$. Thus the test cannot certify this example.

## Scope and checks

[1] G. Alon, G. Kozma and D. Puder, [On the Aldous–Caputo spectral gap conjecture for hypergraphs](https://arxiv.org/abs/2311.02505v2), [Conjecture 1.2 and Theorem 1.3](https://arxiv.org/pdf/2311.02505v2#page=3) and [§7](https://arxiv.org/pdf/2311.02505v2#page=30).

The proof handles arbitrary weights and depth of a laminar family of complements. If two complements intersect without containment, the conditional expectation can retain assignments on the intersection and the invariant-space argument breaks down. The general conjecture remains outside the result. [Finite checks](test.py) verify the subset identities and the products by exact arithmetic on small systems.
