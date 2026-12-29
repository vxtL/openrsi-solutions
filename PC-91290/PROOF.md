# A cross-block test for PC-91290

Partial result for [PC-91290](https://github.com/OpenRSI-Foundation/physics-commons/issues/11535), 29 December 2026. The argument and integer checks below give a gap strictly below $43/125=0.344$ for all admissible pairs. This falls short of the requested $1/3$.

This is an extension of [Titov's submission #13258](https://github.com/OpenRSI-Foundation/physics-commons/issues/13258). We use the notation and preliminary results in [its pinned proof, §§2–5](https://github.com/DTitovAI/physics-commons-research/blob/d372a92c2ec999b44c971460aef006d3f4c1144b/pc-91290/proof.md), including the estimates attributed there to [Zhang and Cui, #11535](https://github.com/OpenRSI-Foundation/physics-commons/issues/11535). Titov gives a bound of $0.345$. We combine his compression and product tests with [Yue Ma's spectral envelope from #12446](https://github.com/yuema137/physics-commons-tasks/blob/f4442d045baff2c38e2078ca56cc11fae32a3bc7/results/pc-091290-concurrence-gap/PC-91290.md). Titov explicitly suggested coupling the even block to the remaining rows in §7. We implement that suggestion via a two-column inequality and a two-branch exclusion test. The combination admits an exhaustive integer certificate at $0.344$. We use analytic inequalities from these works, without assuming their reported numerical bounds.

## 1. Reduction

The states $\rho,\rho'$ are two-qubit density matrices of rank at most three. Their Bloch data are $(a,b,T)$ and $(pa,qb,rT)$, where $p,q$ are the two ratios of unprimed to primed analyzing powers and $r=pq$. Each of the four analyzing powers lies in $[1/3,2/3]$. Assume $c=C(\rho)>d=C(\rho')$ and $c-d\ge g=43/125$. Use the reduction in §§2–4 of Titov's proof. The crossed ratios can be ordered $1/2\le p<1<q\le2$. We treat $r\ge1$ explicitly below. For the remaining branch take $r<1$. Let $w=|a|^2$, $B=|b|$, $\delta=1-r$, and choose a unit kernel vector of $\rho'$ in Schmidt form $C_0|00\rangle+S_0|11\rangle$ with $u=C_0^2-S_0^2>0$, $k=2C_0S_0$. Write $\xi=a_z,\eta=-b_z$, $Z=qB$, and $s_q=\sqrt{1-q^{-2}}$.

For $p\ge p_0$ with $p_0\in\{1/2,101/200\}$ define $Q=p_0^2$ and
$$
z_0=\frac{r(1-r)}{r-Q}\frac{1+k\sqrt{1-Q/r^2}}u .
$$
From Titov (4) and (6), retaining the signed component in the derivation of (4),
$$
Z\ge q\eta\ge z_p:=\frac{q\delta(1+ks_q)}{(q-p)u}\ge z_0,
\qquad (1\pm p^2)Z^2\ge(1\pm Q)z_0^2,
\qquad Q z_0^2\le r^2(1-c^2).
$$
For the step $z_p\ge z_0$, apply Titov's logarithmic derivative calculation **after** substituting the compression lower bound. It gives $(1\pm p^2)z_p^2\ge(1\pm Q)z_0^2$ for each sign. Adding and taking square roots gives the required ordering. The displayed bounds with $Z$ alone would not prove that ordering. The case $u=0$ is impossible for $r<1$, since the local Bloch vectors of the maximally entangled null ray vanish, giving $\langle4\rho'\rangle=\langle4r\rho\rangle+\delta>0$ on it.

For clarity, if $x\ge y\ge z$ are the three unprimed spin-flip roots and $t=x^2+y^2+z^2$, define
$$
 W=-\det(T-ab^\mathsf{T})=c^2(2t-c^2)+8cxyz.
$$
Since $c>0$, the displayed expression gives $W>0$. The exact data give $W'=r^3W>0$. By the rank-three factorization in the original proof, this forces positive primed concurrence $d=x'-y'-z'>0$ for ordered primed spin-flip roots $x',y',z'$. Thus the same formula holds for the primed state with concurrence $d$ and sum of squared roots $v$. These identities, the bounds $c^2\le t\le (1+c^2)/2$, $w,B^2\le1-c^2$, and the sign reduction above use [the original proof, §§2–3](https://github.com/DelicateNorman/rank-three-spin-gap/blob/5894230ef884c866bd3653ea3cc3bf748addbe32/proof.md). The quantities $W,W'$ are positive. Although §4 of Titov's proof lists two endpoints $p_0$, its monotonicity argument applies on every subinterval of $1/2\le p<r<1$, including our intermediate endpoint $101/200$.

For completeness, if $r\ge1$, the same determinant identities require $4c^4\le d(1+d)^2$ since $W\ge c^4$ and $W'\le d(1+d)^2/4$. If $c-d\ge h=13/40$, set $s=c-1/2\ge-7/40$. Then
$$
4c^4-(c-h)(1+c-h)^2
=4s^4+7s^3+\frac{139}{40}s^2+\frac{333}{1600}s+\frac{537}{64000}
\ge\frac94 s^2+\frac{333}{1600}s+\frac{537}{64000}>0.
$$
The last quadratic has discriminant $-82431/2560000$. This contradicts $d\le c-h$ and rules out this branch without a numerical root test.

## 2. The odd columns

We use this additional test only for $1/2\le p\le101/200$, $k\le0.285$ and $qu>1$. Put
$$
\lambda=\frac{k+u\sqrt{q^2-1}}{1+qu},\quad
e=|00\rangle+\lambda|11\rangle,\quad R=4r\rho .
$$
In the even block of $R$, the diagonal entries are $D/u-\delta\pm r(\xi-\eta)$ and the off diagonal is $-kD/u$, where $D=q\eta-p\xi$. These follow from §3 of Titov's proof. Thus $D\ge(1+k)\delta/u$, and the first diagonal entry is nonnegative. In particular
$$
\xi\le\frac{Z-(1+k)\delta/u}{p},
\qquad -\xi\le\frac{(1-pu)Z-\delta u}{p(qu-1)} .
$$
With $\ell=S_0/C_0$ and $m=\sqrt{(q-1)/(q+1)}$, substitution gives $\lambda=(\ell+m)/(1+\ell m)$ and $(1+\lambda^2)/(1-\lambda^2)=(q+k\sqrt{q^2-1})/u$. In particular $0<\lambda<1$. This choice satisfies $1+\lambda^2-2k\lambda=qu(1-\lambda^2)$, and direct substitution gives
$$
e^\dagger R e=(1-\lambda^2)(q-p)(q\eta-z_p).
$$

Define $\alpha=a_x-ia_y,\ \beta=b_x-ib_y$. Only in this paragraph, reuse $x,y,z,t$ as matrix entries. For the primed matrix $4\rho'$ name the entries in positions $(00,10),(01,11),(00,01),(10,11)$ respectively $x,y,z,t$. Partial traces and the kernel equation give
$$
x+y=2p\alpha,\quad z+t=2q\beta,\quad C_0 x+S_0\bar t=C_0 z+S_0\bar y=0.
$$
Solving these equations and applying (3) of Titov's proof gives
$$
\begin{pmatrix}e^\dagger R|10\rangle\\\overline{e^\dagger R|01\rangle}\end{pmatrix}
=\alpha A+q\bar\beta\,B_1,
\quad
A=\begin{pmatrix}r-(1-\lambda k)p/u\\\lambda r+(\lambda-k)p/u\end{pmatrix},
\quad
B_1=\begin{pmatrix}\lambda p+(\lambda-k)/u\\p-(1-\lambda k)/u\end{pmatrix}.
$$
Positivity bounds the squared norm of the column on the left by $4r\,e^\dagger R e$, by summing Cauchy–Schwarz over the two odd vectors and using $\mathrm{tr} R=4r$.

For any $\epsilon>0$ either $Z\ge z_0+\epsilon$, which strengthens the lower bound on $(1-p^2)Z^2$ to at least $(1-(101/200)^2)(z_0+\epsilon)^2$, or $Z<z_0+\epsilon$. In the second case the reverse triangle inequality yields
$$
|\alpha|\,\|A\|\le
\sqrt{4r(1-\lambda^2)(q-p)\epsilon}
+\|B_1\|\sqrt{(z_0+\epsilon)^2-z_0^2}.
$$
Together with the bounds on $\xi$ this caps $w=\xi^2+|\alpha|^2$. Both branches are required for a successful exclusion.


## 3. Ma's spectral envelope

We give the short derivation to specify exactly how [Ma's result](https://github.com/OpenRSI-Foundation/physics-commons/issues/12446) enters the test. Ma's variables $B(d,v)$ and $F(d,v)$ are $2X-d$ and $J(d,v)$ in the notation below.

Write $x'\ge y'\ge z'\ge0$ for the primed spin-flip roots, $v=x'^2+y'^2+z'^2$, $d=x'-y'-z'>0$. By the factorization in §2 of Titov's proof,
$$
W'=d(2x'-d)(d+2y')(d+2z')\le d(2x'-d)x'^2 .
$$
But $v\ge x'^2+(x'-d)^2/2$, hence
$$
W'\le J(d,v):=d(2X-d)X^2,\qquad X=\frac{d+\sqrt{6v-2d^2}}3 .
$$
For $v\ge d^2$, $J_v=2dX$ and $J_d=2X(X^2-d^2)$, both nonnegative. Thus $J$ is convex in $v$ and increasing in each input.

## 4. Finite inequalities and verification

Let $e_3(\rho')$ be the third elementary symmetric polynomial of the eigenvalues of $\rho'$. By (5) of Titov's proof, $x'y'z'=k e_3(\rho')\le k E(P)$ for $P=\mathrm{tr}[(\rho')^2]$. On $[1/3,1]$ put
$$
E(P)=\frac{(1+2h)(1-h)^2}{27},\qquad h=\sqrt{(3P-1)/2}.
$$
Use its tangent $(5-9P)/54$ on the left and zero on the right. The extension is decreasing in the weak sense and convex. Let $L$ be a certified lower bound for $(1-p^2)Z^2$, normally $(1-Q)z_0^2$. Titov's equation (7) gives
$$
\begin{aligned}
 v &\le V(t,w)=r^2t+\tfrac14(1-r^2+(r^2-Q)w-L),\\
 P &\ge P_0(w)=r^2 c^2+\tfrac14(1-r^2+(r^2+Q)w+(1+Q)z_0^2).
\end{aligned}
$$
The second inequality uses the original exact expression before reducing $v$. In particular, it remains valid if we strengthen $L$.

Write $d_0=c-g$, $t_0=c^2$, $t_1=(1+c^2)/2$, $V_*(t,w)=\max\{V(t,w),d_0^2\}$, $Y(t)=r^3c^2(2t-c^2)$. The necessary inequalities are
$$
\begin{aligned}
4Y(t_0)&\le d_0(1+d_0)^2,\\
F(w)&=d_0^2(2V_*(t_0,w)-d_0^2)+8d_0 k E(P_0(w))-Y(t_0)\ge0,\\
H(w)&=\max_{i=0,1}[J(d_0,V_*(t_i,w))-Y(t_i)]\ge0.
\end{aligned}
$$
For the first two use Titov §5. In the second, before replacing $t$ by $t_0$, the derivative of the positive $V_*$ term is at most $2d_0^2r^2$ whereas $Y'(t)=2r^3c^2$. Since $(d_0/c)^2\le(1-g)^2<1/2<r$, the test is most permissive at $t_0$. In the last, first increase $v$ to $V_*$ and then $d$ to $d_0$. Convexity in $t$ justifies the endpoint maximum. Both $F,H$ are convex in $w$. The script checks that their upper chords on the allowed interval $[0,1-c^2]$, shortened when §2 permits, cannot be simultaneously nonnegative. It may also split this interval at its midpoint. Opposite endpoint failures require comparing products, as in Titov §6.

Run `python3 -B parallel.py`. The two parameter domains start at $p_0=101/200$ and $p_0=1/2$. Only the latter uses §2, as it need only cover $p\le101/200$. Boxes cover $g\le c\le1,\ p_0\le r\le1,\ 0\le k\le1$. Each split shares the midpoint between children. The implementation uses integers on a grid of $10^{-9}$ with floor, ceiling and integer square root. In the code $c,C$ denote endpoints and likewise for $r,k$. Variable `z` bounds $z_0$ below and `Z` bounds it above. The first factor decreases in $r$ and the remaining factor increases in $r,k$. The term $r^{3/2}-r^2$ takes its minimum at an endpoint. For $j=r^{3/2}c^2$, the grouped expression in $F$ is $2d_0^2(V_*-j)-(j-d_0^2)^2$. Subtracting only the square of the positive part at a lower bound is safe.

For §2 the code uses lower and upper bounds on $\lambda$ obtained by separate substitution in its numerator and denominator. It bounds the two coordinates of $A$ below by nonnegative lower bounds for their magnitudes, using zero when needed. The first coordinate of $B_1$ uses both endpoints with signs respected. The second is negative in the active range $k\le0.285$. The entry named `sq` bounds the first radicand. The sign test $qu>1$ uses lower endpoints. After a successful coordinate estimate, the actual upper chord endpoint is $\min(1-c^2,\texttt{limit})$. Its lower bound is $\min(1-C^2,\texttt{limit})$ in real units. A failed test causes subdivision, never acceptance. An unresolved box at the precision limit raises an exception. The elapsed time displayed by the script has no role in these comparisons.


## 5. Reproduction record

The [four-process log](run.txt) covers 6,555,247 terminal boxes. The region starting at $p_0=101/200$ used 259,563. On the other region the 14 contiguous initial spans in $c$ together used 6,295,684 boxes. Of these 5,972,752 required the two-branch test from §2. All boxes were excluded. The bookkeeping script checks the exact joins in the log. A fresh run of the main program recomputes the actual exclusions. A [C++ replay](replay.cpp) instead starts with one box on each branch. It excludes [7,056,263 terminal boxes](cpp_output.txt) and uses the same mathematical estimates with checked signed integer arithmetic. The counts on the lower branch differ because the initial partitions differ. Thus the proposed global upper bound is strict. The requested $1/3$ remains open. See [the work log](log.md) for AI assistance, prior results and checks.
