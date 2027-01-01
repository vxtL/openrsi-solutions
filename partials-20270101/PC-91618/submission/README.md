# Certified frequency separation on a circular clamped plate

Partial result and verifier for [PC-91618](https://github.com/OpenRSI-Foundation/physics-commons/issues/15872). The result below concerns frequency differences, with all radial indices allowed. No general exclusion of coincidences is claimed.

## Result

Use the notation of the proposal. For orders $0\le m<k$, let $x,y>0$ be arbitrary roots of $W_m$ and $W_k$ respectively. Set $D=k^2-m^2$ and $T=3(k(k+1)-m(m+1))$. Then

- for $k=m+1$, $|x^2-y^2|\ge x/8$,
- for $k=m+2$, $|x^2-y^2|\ge(m+1)/54$,
- for $x\ge T$, the gap is at least $x/8$ when $k-m$ is odd and $D/24$ when it is even.

The [integer verifier](check.py) extends the estimates to finite intervals below $T$ when its tests pass. Its [replay](checks.txt) certifies
$$
|x^2-y^2|\ge 1/10\qquad(x\ge512)
$$
for all 820 pairs with $k\le40$ and all 384 additional pairs with $41\le k\le56$ and $k-m$ even. The sample for $(m,k)=(0,54)$ gives the stronger bound 5 for $x\ge512$. No lower cutoff on $y$ is imposed.

[Earlier submission #16054](https://github.com/OpenRSI-Foundation/physics-commons/issues/16054) gives noncoincidence up to $x=512$ for all orders and for all frequencies through order 39. Combining its first bound with our independent high-frequency estimates excludes coincidences at all frequencies for the 1,204 pairs above. This last combination uses [the earlier low-frequency computation](https://github.com/gitchw/physics-commons-contributions/tree/2c8b88cbec639c1b3901bb596e81d23d3532790a/pc91618), which we did not rerun. Our quantitative bounds themselves do not use that computation. Qualitative exclusions for gaps one and two were already known [1]. Of the 1,204 pairs, 424 have upper order above 39 and 406 of these have order gap greater than two. These counts compare only the stated ranges.

## 1. From residuals to a frequency gap

Write $r_j(s)=I_{j+1}(s)/I_j(s)$. By the [ordinary](https://dlmf.nist.gov/10.6) and [modified](https://dlmf.nist.gov/10.29) Bessel recurrences, for $s>0$,
$$
W_j/I_j=J_{j+1}+r_jJ_j,\quad
r_j=1/(2(j+1)/s+r_{j+1}),\quad
r_j'=1-(2j+1)r_j/s-r_j^2 .
$$
The [series](https://dlmf.nist.gov/10.25) gives positivity and $r_j(s)\sim s/(2j+2)$ near zero, with positive derivative there. A first zero of $r_j'$ would have $r_j''=(2j+1)r_j/s^2>0$, which is impossible. Thus $0<r_j<1$ and $0<r_j'<1$.

Every positive root in order $j$ exceeds $\max(j,2)$. Indeed $J_j$ is positive up to 2 by the [alternating series](https://dlmf.nist.gov/10.2) (at $j=0,s=2$ pair off the nonzero tail after the first two terms). For $j>0$, up to $s=j$, positivity propagates from zero by $(sJ_j')'=(j^2/s-s)J_j$. The same statements apply to $J_{j+1}$.

The vector $(J_k,J_{k+1})$ never vanishes, by the derivative recurrence and uniqueness of the Bessel ODE. Use a continuous lift
$$
\phi_k(s)=\arg(J_k(s)+\mathrm iJ_{k+1}(s))+\arctan r_k(s).
$$
Then $\sin\phi_k(y)=0$. For $|y-x|<1$, throughout the connecting interval $s>\max(2,k-1)$, so
$$
|\phi_k'(s)|=\left|1-\frac{(2k+1)J_kJ_{k+1}}{s(J_k^2+J_{k+1}^2)}+\frac{r_k'}{1+r_k^2}\right|
\le 2+\frac{2k+1}{2s}<4.
$$
If the distance is at least one the same lower estimate follows trivially. Consequently
$$
|y^2-x^2|\ge x|\sin\phi_k(x)|/4.
$$

## 2. Exact propagation at a root of order m

Evaluate all functions at $x$. Normalize $b_j=J_j(x)/J_m(x)$ and put $\alpha_j=2(j+1)/x$. The initial pair and recursion are
$$
b_m=1,\quad b_{m+1}=-r_m,\qquad b_{j+2}=\alpha_jb_{j+1}-b_j.
$$
In particular
$$
|\sin\phi_k(x)|=\frac{|b_{k+1}+r_k b_k|}{\sqrt{1+r_k^2}\sqrt{b_k^2+b_{k+1}^2}}.
$$
For gap one the two entries are negative and $|b_{m+2}|\ge1>|b_{m+1}|$, giving a sine of at least $1/2$. For gap two the case $|y-x|\ge1$ is immediate. Otherwise $x>k-1=m+1$, so $\alpha_m<2,\alpha_{m+1}<4$ and $r_m>1/3$. The numerator equals $2\alpha_m r_m/r_{m+1}$ by substitution. The denominator is below 18 since $|b_{m+2}|\le3$ and $b_{m+3}=r_m-\alpha_{m+1}(1+\alpha_m r_m)$ has absolute value at most 12. This gives a sine of at least $\alpha_m/27$.

Now let $x\ge T$. Then $\sum_{j=m}^{k-1}\alpha_j\le1/3$ and $r_j\ge3/4$ for $m\le j<k$. At $j=m+2h$ write $P=(-1)^h b_j$ and $B=(-1)^{h+1}b_{j+1}$. Advancing two orders gives
$$
P_+=P+\alpha_j B,\qquad B_+=B-\alpha_{j+1}P_+.
$$
Starting at $(1,r_m)$, induction gives $1\le P\le4/3$ and $0<B\le1$ because the total increase in $P$ is at most $1/3$ and the total decrease in $B$ at most $4/9$. For an odd gap the last one-step move thus gives two entries of the same sign with magnitudes $B$ and $P+\alpha_j B\ge B$. Again the sine is at least $1/2$.

For an even gap set $G=r_j P-B$. Substitution gives
$$
G_+=\left(1-\frac{\alpha_j}{r_{j+1}}\right)G+
 2\alpha_j\frac{r_j}{r_{j+1}}P .
$$
Initially $G=0$. All multipliers are positive and any product of them is at least $1-\sum\alpha_j/r_{j+1}\ge5/9$ over the two-step starts. Thus the final numerator equals $G$ and is at least
$$
\frac56\sum_{j=m,m+2,\ldots,k-2}\alpha_j=\frac{5D}{12x}.
$$
The denominator is at most $5\sqrt2/3<5/2$. This yields the claimed $D/24$ frequency gap.

## 3. Certificate semantics

From this directory use standard-library Python 3.9 or later.

    python3 -B check.py example.json
    python3 -B test.py
    python3 -OB test.py

The seven integer inputs specify the orders, the lower cutoff on the root $x$ (not on $x^2$), the requested positive frequency gap as a numerator and denominator, the depth of the modified Bessel recurrence, and a subdivision budget. A successful check certifies that gap for every such $x$ and every root $y$ of the other order. A rejection is inconclusive.

For $X=\max(2,m,\text{cutoff})$, the analytic tail applies above $\max(X,T)$. The remaining interval $[X,T]$, if nonempty and needed, is subdivided. On each box $[a,b]$ start with $r_{k+\text{depth}}\in[0,1]$ and use the downward recurrence. Use the resulting ranges for $r_m,r_k$ in Section 2. All operations use outward-rounded integer intervals in units of $2^{-96}$. A denominator bound follows by replacing $1+r_k^2$ by 2 and taking one plus a floored integer square root. A box passes if its lower sine bound times $a/4$ meets the target. This tests a necessary inequality at any possible root of $W_m$ in the entire box. No numerical root finder is trusted.

The implementation limits order to 100,000, angular gap to 300, depth to 1,000 and subdivisions to 8,192. Large boxes may enclose a vanishing numerator even where no order-$m$ root exists. Input limits and inconclusive cases must not be interpreted as physical restrictions.

[1] Y. Lvovsky and D. Mangoubi, [Bounded multiplicity for eigenvalues of a circular vibrating clamped plate](https://arxiv.org/abs/1907.12855), Theorem 4.1. See also [Mangoubi and Rosenblatt](https://arxiv.org/abs/2411.07564), Conjecture 1.3.

OpenAI Codex assisted with the proof, literature checks, code and tests. 1 January 2027. The all-orders question is open here. No priority claim is made.
