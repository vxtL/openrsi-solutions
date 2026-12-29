# Order 128 and sharp stability for flat-center solenoids

**Partial result for [PC-91314](https://github.com/OpenRSI-Foundation/physics-commons/issues/12114).** The all-order uniqueness question remains open here. We build on the [note by X. Zhang and Z. Cui](https://github.com/DelicateNorman/short-positive-solenoid/blob/5ae0290e63d85cac99ea0c7f99ee2b5637f1d559/proof.md), especially §§2, 3, 7, and use [their search code](https://github.com/DelicateNorman/short-positive-solenoid/blob/5ae0290e63d85cac99ea0c7f99ee2b5637f1d559/finder.py) to obtain untrusted trial centers. Their note certifies orders 1 through 48. This note gives an independent certificate implementation, additional finite results, and a stability theorem conditional only on the specified contacts and rank.

## Results

* Every order $1\le n\le128$ has a unique shortest nonnegative winding with exactly $n+1$ physical positions, even among general Borel measures. The extra range is $49\le n\le128$. For example $3.1300226706227271539858736<L_{128}<3.1300226706227271539858738$.
* For these orders, every monomial coefficient of the residual polynomial in (2) is strictly positive. Thus it stays positive on the **entire nonnegative half-line**. Also, consecutive optimal arrays in this range interlace strictly. Neither observation is extrapolated.
* At every order with the certificate proved below, the distance of a nearly optimal winding to the optimal one admits a square-root bound. For $n\ge2$ the exponent is sharp even on exactly flat windings. Section 3 gives the precise normalization.

## 1. The contact certificate

Consider nonnegative finite Borel measures $\mu$ supported in $[-L,L]$ for unit-radius circular coils. Normalize the on-axis field $B(z)=\int K(z-x)\,d\mu(x)$ by $B(0)=1$ and set its derivatives of orders $1,\ldots,2n+1$ at zero to zero. The infimum of these feasible half-lengths $L$ is denoted by $L_n$.

Set $K(x)=(1+x^2)^{-3/2}$ and $t(x)=1/(1+x^2)$. Treat $\nu=K\mu$ as a probability measure on the **signed** axis, keeping both signs distinct. On each bounded interval $K$ is positive and bounded away from zero, so the change preserves supports and differentiation under the integral is valid. Let $p_k(x)$ be the coefficient of $z^k$ in $K(z-x)/K(x)$. The flatness constraints are zero integrals of $p_1,\ldots,p_{2n+1}$. The [Gegenbauer generating function](https://dlmf.nist.gov/18.12.E4) gives $p_{2j}=b_j(t)$ with $b_j=t^j C_{2j}^{3/2}(\sqrt{1-t})$. To generate coefficients, use

$$
 b_j=t^j\sum_{k=0}^j d_k t^k,\quad d_0=(2j+1)(j+1),\qquad
 \frac{d_{k+1}}{d_k}=-\frac{(j-k)(2j+3+2k)}{2(k+1)(k+2)} .
$$

Indeed $d_0=C_{2j}^{3/2}(1)$ by the generating function. Substitution of $t=1-u^2$ into the [Gegenbauer differential equation](https://dlmf.nist.gov/18.8) yields $t(1-t)y''+(2-5t/2)y'+j(j+3/2)y=0$ for $y=b_j/t^j$.

Write $m=\lceil n/2\rceil$ and $e=n+1-2m$. Take $0<t_1<\cdots<t_m<1$, append $t_{m+1}=1$ only when $e=1$, and use positive masses $v_i$. In the order of variables $t_1,\ldots,t_m,v_1,\ldots,v_{m+e}$ solve

$$
 F_j=\sum_i v_i b_j(t_i)-\mathbf1_{j=0}=0,\qquad 0\le j\le n. \tag{1}
$$

Splitting each free-node mass equally between $\pm\sqrt{1/t_i-1}$ and leaving any center mass intact gives feasibility by parity. Write $\nu_*$ for this symmetric probability measure, $S$ for its support and $L$ for its half-length. The physical ampere-turns at each site are the corresponding probability mass divided by $K$ there.

At a root with invertible Jacobian $J$, let $\lambda^T$ be the **first row** of $J^{-1}$. Put $q=\sum_{j=0}^n\lambda_j b_j$. The mass columns imply $q(t_i)=0$ for all $i$, hence $\lambda_0=\sum_i v_i q(t_i)=0$. The node columns give $v_i q'(t_i)=\mathbf1_{i=1}$ for $1\le i\le m$. All $b_j$ for $j>0$ vanish at zero. Thus

$$
 q(t)=t(t-t_1)(1-t)^e\prod_{i=2}^m(t-t_i)^2 R(t),\qquad \deg R\le n-1. \tag{2}
$$

If $R>0$ on $[t_1,1]$, every feasible probability on $[-L,L]$ integrates the nonnegative function $q(t(x))$ to zero. Consequently its support lies in $S$.

**Why a separate odd determinant is unnecessary.** We use the $n+1$ lower bound on the physical support of any finitely supported feasible winding proved by the meridional gradient index in Zhang and Cui, §3. On *any* feasible support of exactly $n+1$ positions, the columns of $A=(p_k(s))_{0\le k\le 2n+1,\ s\in S}$ are independent. Otherwise a nonzero real kernel vector has both signs by the constant row. Move the positive masses along it to the first zero mass. This preserves every moment and contradicts the lower bound. Thus there is a unique feasible measure on $S$, which uses all positions. This proves global minimality and uniqueness.

## 2. The finite calculation

[verify.py](verify.py) uses real Arb balls and [trials.json](trials.json). Decimal centers are parsed and replaced by dyadic midpoints $c$. Set $r=10^{-248}$ and let $X$ be the closed max-norm box of radius $r$. For each polynomial $g=b_j$, the derivative over a coordinate interval is enclosed by $g'(c_i)+[-r,r]g''(X_i)$, then its value by $g(c_i)+[-r,r]g'(X_i)$. These mean-value enclosures limit cancellation in high orders. Form a ball matrix $[J]$ enclosing every Jacobian there. Verify node order, strict mass positivity, and for $C$ the dyadic midpoint of an approximate inverse of the midpoint matrix, verify

$$
 \rho\ \ge\ \sup_{X}\|I-CJ\|_\infty,\quad \rho<1/4,\qquad
 \|CF(c)\|_\infty<r/2 .
$$

Here the matrix norm is the maximum absolute row sum, computed with outward bounds. The map $x\mapsto x-CF(x)$ contracts $X$ into itself, and $C$ and each Jacobian are nonsingular. The fixed point solves (1). For its exact Jacobian, $J^{-1}=(I-(I-CJ))^{-1}C$. The geometric series implies

$$
 |\lambda_j-C_{1j}|\le\frac{\rho}{1-\rho}\max_i |C_{ij}|
$$

where $1$ means the first row and $j$ indexes equations from zero. This single preconditioner certifies the dual without an additional solve. After setting $\lambda_0=0$, divide the enclosing polynomial successively by the monic linear factors in (2), reversing the sign for $1-t$. Exact divisibility follows from (1) and the inverse identity. The remainder checks alone would be insufficient. Every one of the $n$ coefficients obtained for $R$ has positive lower bound in each run.

[results.txt](results.txt) records 128 enclosures and 8,256 coefficient checks. [patterns.py](patterns.py) takes the same verified boxes, converts them to ordered physical positions $x_{n,1}>\cdots>x_{n,n+1}$ and checks $x_{n+1,i}>x_{n,i}>x_{n+1,i+1}$ for all $1\le n<128$ and $1\le i\le n+1$. These comparisons depend on successful certification of the same trials.

## 3. Stability for an arbitrary certified order

Using a dual function with quadratic growth away from prescribed sites is related to the localization estimates in [approximate super-resolution, §4](https://arxiv.org/pdf/1809.05994#page=10). See also [nonnegative super-resolution, Theorem 11](https://arxiv.org/pdf/1804.01490#page=11) for stability under other sampling conditions. Here the support interval itself can grow, and our sharpness examples preserve all required moments.

Assume (1) has the stated positive solution with invertible Jacobian and $R>0$ on $[t_1,1]$. Let $\nu$ be any probability on $[-L-\delta,L+\delta]$, $0\le\delta\le1$, and let $\varepsilon=\max_{1\le k\le 2n+1}|\int p_k\,d\nu|$. In the ordinary transport distance on the axis,

$$
 W_1(\nu,\nu_*)\le C_n\sqrt{\delta+\varepsilon}. \tag{3}
$$

Constants may depend on the certified solution. Put $d(x)=\operatorname{dist}(x,S)$ and $Q(x)=q(t(x))$. On $[-L,L]$, $Q\ge c d^2$ for some $c>0$. Indeed the interior zeros are exactly double, including the center when present because $1-t(x)=x^2t(x)$. The endpoint zeros are simple. The inequality follows by local Taylor expansions and compactness. On the added strips, $d\le\delta$ and $Q\ge-M\delta$, with $M=\sup_{[-L-1,L+1]}|Q'|$. Consequently

$$
 \int d^2\,d\nu \le \delta^2+\big(M\delta+\|\lambda\|_1\varepsilon\big)/c .
$$

Project to nearest sites in $S$, breaking ties to the left. The transport cost is at most $D=(\int d^2\,d\nu)^{1/2}$. The projected mass vector $w$ satisfies $\|A(w-w_*)\|_\infty\le\varepsilon+H D$, where $w_*$ gives the optimal masses and $H=\max_k\sup_{[-L-1,L+1]} |p_k'|$. The full column rank proved in §1 gives $\|w-w_*\|_1\le C(\varepsilon+HD)$ by a fixed left inverse. Moving the remaining excess within $S$ costs at most $L\|w-w_*\|_1$. This proves (3) when $\delta+\varepsilon\le1$, and bounded support handles larger errors.

**Sharp exponent for $n\ge2$.** Pick an interior symmetric orbit of sites, which may be the center. In (1), replace each contribution from that orbit by the equal average at positions displaced by $+h$ and $-h$ in physical coordinates. Keep the other sites and all masses as variables exactly as before, including the underlying free node of the split orbit if it has one. The modified equations are smooth and even in $h$ near zero and their variable Jacobian at zero is $J$. The implicit function theorem gives an even local solution whose variables change by $O(h^2)$. All masses remain positive, symmetry enforces every odd equation, and the extreme sites remain the unsplit outer pair. Write $\nu_h$ and $L(h)$ for the resulting probability measure and half-length. The resulting exact design has excess half-length $0<\delta(h)=O(h^2)$ for small $h\ne0$, by minimality and uniqueness. A fixed positive fraction of its probability is at distance at least $|h|/2$ from $S$. Hence $W_1\ge c'|h|$, excluding any exponent larger than $1/2$ even with $\varepsilon=0$.

**Coefficient of the length change.** Let $s$ be a representative of the split orbit, and $v_j$ its total probability, counting the center once if $s=0$. Split the normalized probability at each site. Physical currents at the new positions are obtained by dividing the new masses by the new values of $K$. Put $P(x)=(p_{2k}(x))_{k=0}^n$. At fixed variables the leading change in (1) is $v_jP''(s)h^2/2$ since the orbit contributes even functions. The implicit correction is its negative multiplied by $J^{-1}$, up to $O(h^4)$ by smooth even dependence. The first row gives
$$
 t_1(h)-t_1=-\tfrac12 v_j Q''(s) h^2+O(h^4),\qquad
 L(h)-L=\frac{v_j Q''(s)}{4Lt_1^2}h^2+O(h^4).
$$
The coefficient is positive by the double contact. Sending each daughter site back to its parent and adjusting the masses costs at most $v_j|h|+O(h^2)$. Integrating the distance from $S$ gives a matching lower estimate. Thus along this particular family
$$
 \lim_{h\to0}\frac{W_1(\nu_h,\nu_*)}{\sqrt{L(h)-L}}
 =2t_1\sqrt{L v_j/Q''(s)} .
$$
This is a directional limit. No optimal global constant is claimed.

## Scope and provenance

The support lower bound, even-variable parametrization, contact strategy, and numerical search originate with Zhang and Cui. The inverse-row implementation, coefficient and interlacing checks, and stability argument were developed with OpenAI Codex assistance for this draft. No universal contact-sign claim is made. A failed check is inconclusive.
