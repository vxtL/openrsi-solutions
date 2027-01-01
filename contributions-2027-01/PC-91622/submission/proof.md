# Cutoff by averaging contractions over the edges of a quotient

**Partial result for [PC-91622, #15880](https://github.com/OpenRSI-Foundation/physics-commons/issues/15880) ([approval](https://github.com/OpenRSI-Foundation/physics-commons/issues/15880#issuecomment-8250932976)).** We give a sufficient condition for the entire lazy total-variation profile of an expander to agree, asymptotically in its mixing window, with that of a smaller graph. The condition allows every individual transition between neighboring fibers to have a nonconstant invariant direction. We construct vertex-transitive examples whose fibers have four times as many vertices as the quotient, and prove that the full graphs fail long-range expansion.

## 1. Transfer estimate

Let $G$ be a simple $d$-regular graph on $n$ vertices. Replace each vertex $x$ by a fiber of $m$ points. Across each base edge $xy$ put a simple $k$-regular bipartite graph on the two fibers. There are no other edges. Call the resulting $dk$-regular graph $\widetilde G$. Write $M_{xy}$ for the corresponding $m$-by-$m$ adjacency block divided by $k$, so $M_{xy}$ is doubly stochastic and $M_{yx}=M_{xy}^{\mathsf T}$. All norms on fiber vectors below are ordinary Euclidean norms.

Suppose for every $x$ and every mean-zero row vector $v$ on its fiber,
$$
 \frac1d\sum_{y\sim x}\|v M_{xy}\|_2^2\le \lambda^2\|v\|_2^2,\qquad 0<\lambda<1 .
 \tag{1}
$$
This can be tested on the symmetric matrix $d^{-1}\sum_{y\sim x}M_{xy}M_{yx}$. No simultaneous diagonalization is assumed. Write $D(t),\widetilde D(t)$ for the worst-start total-variation distances to uniform at integer time $t$ for the half-lazy walks. For every nonnegative integer $b$,
$$
 D(t)\le\widetilde D(t)
 \le D(t)+\Pr\{\operatorname{Bin}(t,1/2)<b\}
       +\tfrac12\sqrt{m-1}\,\lambda^b .
 \tag{2}
$$

**Proof.** Projecting onto $G$ gives its half-lazy walk. Generate the path by first choosing the hold times, then the sequence of base moves, then the fiber transitions given these choices. A move to $y$ has probability $1/d$ conditional on moving from $x$, independent of the incoming fiber position. Given the base path, each move updates the conditional fiber distribution by right multiplication by $M_{xy}$, and each hold leaves it unchanged. Subtract the uniform row vector. By (1), averaged over the next base move the squared norm of the difference is at most $\lambda^2$ times its previous value. Thus given $j$ moves, the expectation over base paths of this squared norm is at most $(1-1/m)\lambda^{2j}$. Cauchy–Schwarz bounds the mean conditional total-variation distance by $\sqrt{m-1}\lambda^j/2$. Splitting at $b$ and then replacing the fiber coordinate by an independent uniform point gives the upper bound. Projection gives the lower one.

The construction also preserves ordinary expansion. For the nonlazy transition matrix, the subspace of functions constant within fibers is the base walk. On its orthogonal complement Jensen's inequality gives
$$
 \sum_x\left\|\frac1d\sum_{y\sim x}M_{xy}f_y\right\|_2^2
 \le \sum_y\frac1d\sum_{x\sim y}\|M_{xy}f_y\|_2^2
 \le \lambda^2\sum_y\|f_y\|_2^2
$$
by (1) and transposition, now writing $f_y$ as a column. In particular the full graph is connected if the base is connected, and its normalized adjacency gap is at least the smaller of the base gap and $1-\lambda$.

## 2. Cutoff and profiles

Take sequences with fixed degrees and uniform $\lambda<1$. Suppose the lazy base sequence has cutoff at $t_n\to\infty$ and
$$
 \limsup_n\frac{\log m_n}{t_n}<\log(1/\lambda).
 \tag{3}
$$
Then the full sequence has cutoff at $t_n$ and has the same limit profile on every window $o(t_n)$ on which the base profile exists. Indeed choose a small $\eta>0$ such that the left side of (3) is below $(1-\eta)\log(1/\lambda)$. Use $b=\lfloor(1-\eta)t_n/2\rfloor$ in (2). The last two errors tend to zero uniformly for integer $t\ge(1-\eta/2)t_n$. The lower bound holds at all times. This proves both assertions.

## 3. An example outside long-range expansion

Let $G$ be a nonbipartite 6-regular Ramanujan Cayley graph of girth at least five on a group $\Gamma$ of order $n$, in a sequence with $n\to\infty$. Such a sequence is given by the classical Lubotzky–Phillips–Sarnak construction with $p=5$ and large primes $q\equiv1\pmod{20}$, see [1, Corollary 1.8] and [2, §§2–4]. Split the six generators into three inverse-closed pairs (self-inverse generators, if any, can be paired together). Write $i(s)$ for the pair of $s$.

In $\Gamma$ let $T$ be the set of endpoints from the identity of all length-two nonbacktracking walks. The girth condition gives $30$ distinct elements and $T=T^{-1}$. Its normalized adjacency matrix is
$$
 C=(A^2-6I)/30 ,
$$
where $A$ is the base adjacency matrix. On constants $C$ has eigenvalue one. Other eigenvalues have absolute value at most $14/30$ because the nontrivial spectrum of $A$ is in $[-2\sqrt5,2\sqrt5]$. Choose any three conjugates $T_i$ of $T$, including equal choices if desired. Their operators $C_i$ obey the same bound by unitary equivalence.

In $E=(\mathbb Z/2\mathbb Z)^2$ let $L_1,L_2,L_3$ be its three subgroups of order two. On the group $\Gamma\times\Gamma\times E$ take the Cayley graph with generators
$$
 (s,t,a),\qquad t\in T_{i(s)},\quad a\in L_{i(s)}
$$
for each of the six base generators $s$. The set is inverse closed, with $360$ distinct nonidentity elements. This graph is simple and vertex-transitive, has $4n^2$ vertices, and projects to the first factor with fiber size $4n$. Each transition between fibers is $C_i\otimes R_i$, where $R_i$ averages on cosets of $L_i$. Each transition preserves the nonconstant parity character trivial on $L_i$. In particular **no individual transition strictly contracts all mean-zero vectors**.

Decompose the fiber space by the four characters of $E$. On the trivial character the mean-zero restriction on $\Gamma$ gives squared contraction at most $(14/30)^2$. On each other character exactly one of the three $R_i$ acts as the identity and the other two vanish. The average squared contraction there is at most $1/3$. Thus (1) holds with $\lambda=1/\sqrt3$. Ordinary expansion of the full sequence follows from Section 1.

By [1, Theorem 1.7 and Corollary 1.13] the base has lazy cutoff at $t_n=3\log_5 n$. Condition (3) holds since $(\log 5)/3<(\log 3)/2$, equivalently $25<27$. The lifted sequence therefore satisfies the question's cutoff conclusion. More precisely, with $\Phi$ the standard normal distribution function, its profile is
$$
 \widetilde D\left(\left\lfloor3\log_5 n+z\sqrt{\log_5 n}\right\rfloor\right)
 \longrightarrow \Phi\left(-z/\sqrt{21/2}\right)
$$
by the same corollary with base degree six.

If the full sequence were long-range expanding with a uniform constant, [1, Corollary 1.13] would put its cutoff at
$$
 \frac{720}{358}\log_{359}(4n^2).
$$
The ratio of this time to $3\log_5 n$ tends to a number strictly less than one. This contradicts the cutoff already proved, even along a subsequence. Thus the lifted examples are beyond the long-range expansion hypothesis on the full graph.

## Comparison with other submissions

The estimates in [#16070](https://github.com/OpenRSI-Foundation/physics-commons/issues/16070), [#16229](https://github.com/OpenRSI-Foundation/physics-commons/issues/16229) and [#16528](https://github.com/OpenRSI-Foundation/physics-commons/issues/16528) bound ratios of mixing times at different thresholds without imposing a quotient hypothesis. With the additional hypothesis in Section 1 we obtain convergence of the whole profile whenever the base profile exists, including in the explicit family above.

## Scope and references

A family need not have a quotient of the given form, and (3) imposes a quantitative comparison of the two mixing scales. The general conjecture remains open here.

1. D. J. Altschuler, [Long-range expanders: construction and cutoff](https://arxiv.org/abs/2609.14945v2), [Theorem 1.7, Corollary 1.8 and Conjecture 1.10](https://arxiv.org/pdf/2609.14945v2#page=3) and [Corollary 1.13](https://arxiv.org/pdf/2609.14945v2#page=4).
2. Z. Stier, [Nonbipartite LPS graphs](https://math.berkeley.edu/~zstier/LPSRamanujanGraphs.pdf), [construction and Theorem 9](https://math.berkeley.edu/~zstier/LPSRamanujanGraphs.pdf#page=5).

Run [test.py](test.py) for finite checks of the conditional contraction, explicit projection comparison and profile constants. They do not estimate an asymptotic limit numerically.
