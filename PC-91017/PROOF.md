# A certificate of spacing concavity on rings of up to twenty sites

This is a computer-assisted partial result for [PC-91017](https://github.com/OpenRSI-Foundation/physics-commons/issues/9112). The [reproduction guide](README.md) includes two integer verification routines.

**Theorem.** Place $n$ particles on the directed cycle with sites $0,\ldots,2n-1$. A jump from $i$ to $i+1$ occurs at rate one when the departure site is occupied and the destination is empty, except at bonds $0$ and $d$, where the rate is $r$. Let $J_d=J_{n,d}(r)$ be the stationary current across one bond. For $2\le n\le10$, $2\le d\le2n-2$ and every real $0<r<1$,

$$
\Delta_d J := 2J_d-J_{d-1}-J_{d+1}
> \frac{7}{20000}\,r(1-r)^2.
$$

We use the same operator $\Delta_d$ on any spacing-indexed family. The proof needs neither a discretization assumption on $r$ nor a conjecture on the signs of current polynomials. The allowed error will be measured *after* extracting the factors that vanish at the two endpoints.

## 1. The generator and two observables

Enumerate all $N=\binom{2n}n$ configurations of $n$ particles on a cycle of length $2n$. Write $T_i h(\eta)$ for the increment of $h$ when a $10$ pair at $i,i+1$ is exchanged, and zero if unavailable. Indices are cyclic. Set

$$
Q_*=\sum_i T_i,\quad R_d=T_0+T_d,\quad
F_d=Q_*-R_d,\quad Q_d(r)=F_d+rR_d.
$$

The graph at unit rates is balanced because every binary cycle has equally many $10$ and $01$ pairs. It is connected as an undirected graph by adjacent exchanges, hence strongly connected. All positive rates preserve that graph. Write $\mu$ for the uniform probability stationary at unit rates, and $\pi_d$ for the unique stationary probability at the given rate. Stationarity applied to site occupancy gives a common current $J_d$ across every bond. Rotation gives $J_{2n-d}=J_d$, so we only construct bounds at spacings $1,\ldots,n$ and use the reflected neighbor at $n$.

### Low rates

Let $S_d$ count enabled slow moves. Then $\pi_d S_d=2J_d/r$. Let $k$ count the particles on sites $1,\ldots,d$ and set $h_0=k(d-k)/(d+1)$. Since $F_d h_0=0$, stationarity and $r>0$ give $\pi_d R_d h_0=0$. Use

$$
 f_d^{\rm lo}=S_d+R_d h_0,\qquad \pi_d f_d^{\rm lo}=2J_d/r.
$$

This removes variation among the states with no fast move. Indeed both segments then have particles packed at their downstream ends. Bond zero can fire precisely when $k<d$ and bond $d$ when $k>0$ for $1\le d\le n$. If $b_+,b_-$ are the two availability indicators, then

$$
 f_d^{\rm lo}=\frac{2}{d+1}\big((d-k)b_++k b_-\big).
$$

Indeed each allowed move contributes one plus its increment in $h_0$. The displayed sum in parentheses is $d$ at every jam, even at $k=0,d$. The full observable is twice the weighted successful-jump observable underlying [Zhang and Cui, Eq. (2)](https://github.com/DelicateNorman/slow-bond-spacing/blob/93bc25773634f386a58cd24ec451ee2512190a51/proof.tex). In their notation $f_d^{\rm lo}=2(A_d-F)$. We use the stationary identity only for positive rates.

### High rates

Let $A$ count all enabled moves. Counting configurations that enable a given move gives $\mu A=2n\binom{2n-2}{n-1}/N=n^2/(2n-1)$. Then $\pi_d A=(2n-2+2/r)J_d$. Write $C h=h-\mu h$ and solve the two centered Poisson equations

$$
 Q_* u=C A,\qquad Q_* v_d=C R_d u .
$$

There is a unique solution of each with zero uniform mean. Existence follows by rank $N-1$ and $\mu Q_*=0$. Since $A$ and $Q_*$ are rotation invariant, so is $u$. Hence $\mu R_d u=2\mu T_0u=\mu Q_*u/n=0$ for every spacing. For $x=1-r$, the identity $\pi_d Q_*=x\pi_d R_d$ applied first to $u$, then to $v_d$, gives exactly

$$
\pi_d A=\mu A+x\mu R_d u+x^2\pi_d R_d v_d .
$$

The last term retains the full rate dependence of $\pi_d$, so the identity has no omitted remainder. Thus with $f_d^{\rm hi}=R_d v_d$,

$$
 \Delta_d(\pi f^{\rm hi})=\frac{2n-2+2/r}{(1-r)^2}\,\Delta_d J.
$$

Here $\pi f$ denotes the family of numbers $\pi_j f_j$. This identity avoids numerical cancellation at the homogeneous endpoint.

## 2. An exact residual bound for the two Poisson equations

Let $\operatorname{osc}(w)=\max w-\min w$. With **counting** norms and scalar products,

$$
 \operatorname{osc}(w)\le n^2\|Q_*w\|_1.
$$

Indeed any two configurations can be connected by at most $n^2$ undirected exchanges even along the line obtained by cutting the ring. Match the ordered particle positions $a_i,b_i$ from the two configurations. Each lies between $i-1$ and $i-1+n$. Moving left-going particles in increasing order and then right-going particles in decreasing order realizes $\sum_i|a_i-b_i|\le n^2$ exchanges. Take a simple path from a minimum to a maximum. Cauchy–Schwarz and balance give

$$
 \operatorname{osc}(w)^2\le n^2\sum_{\eta\to\xi}(w(\xi)-w(\eta))^2
 =-2n^2\langle w,Q_*w\rangle
 \le n^2\operatorname{osc}(w)\|Q_*w\|_1.
$$

For the last inequality subtract the midrange from $w$ in the first slot. The constant case is immediate.

Choose arbitrary integer vectors $U,V_d$ and integer scale $K>0$. Define

$$
 E_u=n^2\|C(KA-Q_*U)\|_1,\qquad
 E_{v,d}=n^2\|C(R_dU-Q_*V_d)\|_1+4n^2N E_u .
$$

The first error bounds $\operatorname{osc}(Ku-U)$. Since $\|R_dw\|_\infty\le2\operatorname{osc}(w)$ and centering at most doubles the sup norm, the second bounds $\operatorname{osc}(Kv_d-V_d)$. In particular

$$
 \|f_d^{\rm hi}-R_dV_d/K\|_\infty\le 2E_{v,d}/K.
$$

[rigor.py](rigor.py) computes these errors using integers and rational numbers. The constant shifts of the proposed vectors never matter. For low rates we use the exact observable and zero error.

## 3. Certificates on intervals

On a rate interval $[a,b]$ let $t=(r-a)/(b-a)$, and write $B_i^m(t)=\binom mi t^i(1-t)^{m-i}$. For each spacing choose an arbitrary vector polynomial $h(t)=\sum_{j=0}^{m-1} B_j^{m-1}(t)h_j$. Let $\tilde f$ be the rational observable with certified sup error $e$ above. Since $Q_d(r)=(1-t)Q_d(a)+tQ_d(b)$, the degree-$m$ Bernstein coefficients of $\tilde f+Q_d(r)h(t)$ are

$$
 c_{d,i}=\tilde f+
 \frac{m-i}{m}Q_d(a)h_i+\frac{i}{m}Q_d(b)h_{i-1},
 \qquad 0\le i\le m,
$$

with zero-weight terms omitted. Form $L_{d,i}=\min_\eta c_{d,i}(\eta)-e$ and $H_{d,i}=\max_\eta c_{d,i}(\eta)+e$. The Bernstein weights are nonnegative and sum to one. Since $\pi_d Q_d(r)=0$,

$$
 \sum_i B_i^m L_{d,i}\ \le\ \pi_d f_d\ \le\ \sum_i B_i^m H_{d,i}.
$$

These scalar bounds hold separately at each $r$ even though the stationary probability varies with $r$ and $d$. All spacings use the same weights. Consequently

$$
 g_d=\min_i(2L_{d,i}-H_{d-1,i}-H_{d+1,i})\le \Delta_d(\pi f).
$$

At $d=n$ use $H_{n+1,i}=H_{n-1,i}$. The enclosures at closed interval endpoints are harmless. We only use stationary identities on $0<r<1$.

## 4. Finite computation and conclusion

We used $m=9$, $K=10^{26}$ and vectors $h_j$ with denominator $10^{12}$. Each table entry is the minimum of $\lfloor 10^8 g_d\rfloor$ over $2\le d\le n$ for the indicated panel. The two left panels use the low-rate observable. The two right panels use the high-rate one. The [full table](reference.json) lists each comparison in increasing $d$ order. Its degree field records the degree eight of $h$. The bounds use the degree-nine basis.

Each of the two verifiers reconstructs the graph and tests strict rational inequalities before rounding down for display. The second implementation checks a power-basis version. On the panel $[p/4,(p+1)/4]$, put $t=z/(1+z)$ and multiply $\tilde f+Q_d(r)h(t)$ by $(1+z)^9$. Its coefficient of $z^i$ divided by $\binom9i$ must equal $c_{d,i}$ from §3, since $(1+z)^9 B_i^9(t)=\binom9i z^i$. The leading coefficient also covers the far endpoint $t=1$.

| $n$ | $N$ | $[0,1/4]$ | $[1/4,1/2]$ | $[1/2,3/4]$ | $[3/4,1]$ |
|---:|---:|---:|---:|---:|---:|
| 2 | 6 | 22857142 | 6349206 | 28828828 | 22222222 |
| 3 | 20 | 7708209 | 2216976 | 12893767 | 8933333 |
| 4 | 70 | 3566540 | 980752 | 6924184 | 4660572 |
| 5 | 252 | 2120677 | 561752 | 4553179 | 2931871 |
| 6 | 924 | 1425306 | 364233 | 3286099 | 2022939 |
| 7 | 3432 | 911013 | 254287 | 2505946 | 1479438 |
| 8 | 12870 | 626007 | 181486 | 1984248 | 1127724 |
| 9 | 48620 | 458023 | 134916 | 1615662 | 887170 |
| 10 | 184756 | 307389 | 104400 | 1344606 | 715602 |

The exact comparisons give $g_d>1/1000$ on the low panels and $g_d>7/1000$ on the high panels. Thus $\Delta_d J>r/2000$ at low rates. At high rates,

$$
 \Delta_d J>\frac{7r(1-r)^2}{1000((2n-2)r+2)}
 \ge\frac{7}{20000}r(1-r)^2.
$$

Both bounds imply the claim. There is no conclusion for unbounded $n$.
