# An ordering of absorption thresholds throughout the Henyey–Greenstein family

Partial result for [PC-91480](https://openrsi.foundation/openrsi-physics/commons/p/PC-091480/).

## 1. Claim and scope

Use the unit slab, uniform incoming radiance on both faces and spherical probability measure of [the proposal](https://github.com/OpenRSI-Foundation/physics-commons/issues/14372). Write $A(s;a,g)$ for the absorbed fraction at scattering depth $s$, absorption depth $a$ and Henyey–Greenstein (HG) parameter $g$. Put
$$
G(s,a,g)=\frac{a A_s(s;a,g)}{2(1-g)},\qquad 0\le g<1.
$$

**Theorem.** For $4/5\le a\le42/25$,
$$
 \partial_g G(0,a,g)>1/125\qquad(0\le g\le1),                 \tag{1}
$$
using continuous extension at the forward endpoint and one-sided derivatives at the ends. At **fixed physical scattering depth** the strict ordering persists:
$$
 \partial_g G(s,a,g)>1/2000
 \quad\text{if}\quad 0\le g<1,\quad 0\le s\le 0.0015(1-g)^2 . \tag{2}
$$

Consequently the unique absorption threshold $a_0(g)$ for the initial slope satisfies $a_0'(g)>0$ **throughout** $[0,1]$. In particular, for each fixed $a$ strictly between $a_0(0)$ and $a_0(1)$ there is exactly one $g_*$ in $(0,1)$ for which the first variation vanishes. The initial slope is positive precisely for $g>g_*$. Beyond that threshold in $g$ an interior global maximum exists by the large-scattering decay in the proposal. Fix $a,s$ satisfying (2) with $s>0$. If an interior $g_*$ satisfies $A_s(s;a,g_*)=0$, then $A_s$ is negative at smaller $g$ and positive at larger $g$ in the stated range.

Here is the dependence on previous work. [Zhang and Cui, §§3–4 and 9–11](https://github.com/DelicateNorman/diffuse-slab-absorption/blob/02c1c60c478174424589b7a68f55d027a63bfcec/proof.md) give $a_0(0)>0.80299$. [#15527, §§4–7](https://github.com/JRMark-Lab/openphysics/blob/00cb27cc79beaf9ac89bcdbd6b82bd5b2dfd182f/PC-91480/proof.md) proves a unique simple crossing with $G_a<0$ at each zero of $G(0,a,g)$, $C^1$ extension and positive endpoint slopes of $a_0$. It also gives $a_0(g)<a_{\rm B}$ where $(1+a_{\rm B})e^{-a_{\rm B}}=1/2$, hence $a_{\rm B}<1.68$ (already $\sum_{k=0}^8 1.68^k/k!>5.36$). By (1) at $a=0.8$, all zeros exceed $0.8$. Thus (1) applies along the whole zero curve and the implicit derivative $-G_g/G_a$ is strictly positive there.

A quantitative consequence is $a_0'(g)>4e^3/16875$. Indeed, (3) and (7) of the note for #15527 express $G(0,a,g)$ as $\int_0^1 K(a/r)w_g(r)\,dr$, where $K'(y)=y^2e^{-y}$ and $\int|w_g|\le1$. For the latter bound average (7) with the reduced HG measure, whose $(1-c)$ moment is one, including at the endpoint. Hence $|G_a|\le\sup_{y>0} y^3e^{-y}/a=27e^{-3}/a$. Apply (1) and $a_0>4/5$.

As stressed in [the review of the problem](https://github.com/OpenRSI-Foundation/physics-commons/issues/16691), the number of stationary points as **$s$ varies** remains open in general. [#15380](https://github.com/OpenRSI-Foundation/physics-commons/issues/15380) settles that issue for $g\le10^{-4}$ and excludes large optical depths. The present inequalities order different angular laws at a common $a,s$.

## 2. Removing the contribution from a single illuminated half-space

Let $P_l$ be the Legendre polynomial with $P_l(1)=1$ and set
$$
 M_l(t)=\int_0^1 P_l(u)e^{-t/u}\,du,\qquad
 w_l(g)=\sum_{j=0}^{l-1}g^j,\qquad b_l=l(l-1)/2 .
$$
Use $w_0=0$. The HG operator has eigenvalues $g^l$ by the generating function and addition theorem. For the fixed-angle kernel with deflection cosine $c$, the corresponding eigenvalues are $P_l(c)$ by the same addition theorem. In all formulas the angular measure for the signed axial cosine is $du/2$.

Write $I$ for the unscattered radiance, $R$ for velocity reversal and $D=1-\mathcal P_g$. The ballistic first-variation identity from the proposal reads
$$
 a A_s(0)/2=\int_0^a \langle RI,D I\rangle\,dt ,
$$
where $t=ax$. Indeed the differentiated transport equation has zero inflow and source $-DI$. The adjoint at $1-RI$ gives $a$ with zero outflow, and $DI$ has zero mean. The $P_l$ coefficient of $I$ is $(2l+1)[M_l(t)+(-1)^l M_l(a-t)]/2$. Expanding the square gives
$$
 G(0,a,g)=\sum_{l\ge0}w_l(g)\frac{2l+1}{2}
 \left[(-1)^l\int_0^a M_l(t)^2\,dt+\int_0^a M_l(t)M_l(a-t)\,dt\right].
$$
This series is absolutely convergent for $g<1$ by Parseval and $w_l\le1/(1-g)$.

In the first integral extend $a$ to infinity and compensate in a remainder. The extended term is the sum of the two individual half-space contributions. For each fixed $c$, with directions having a uniform common rotation and signed normal components $\mu,\nu$, this sum before division by $1-g$ is
$$
 -T(c)=-\mathbb E\left[\mathbf 1_{\mu\nu<0}
           \frac{|\mu\nu|}{|\mu|+|\nu|}\right].
$$
Indeed each half-space has radiance supported on one open hemisphere, with pointwise product zero against its reversal. The scattered cross-product integrates over depth to the displayed fraction on one of the two sign sectors. The expansion of the extended term is justified by the finite depth integral of the squared half-space radiance.

For $\alpha=\arccos c$, project the random normal onto the plane of the two directions. Its length has mean $\pi/4$ and its azimuth is uniform. The two opposite-sign sectors each have angular length $\alpha$. Therefore with $z=\sin(\alpha/2)$,
$$
 T(c)=\frac14\int_0^\alpha
   \frac{\sin\theta\sin(\alpha-\theta)}
        {\sin\theta+\sin(\alpha-\theta)}\,d\theta
 =\frac14\left[1-\frac{1-z^2}{z}\operatorname{atanh}z\right].
$$
The last integral follows by centering at $\alpha/2$. In particular
$$
 f(c)=-\frac{T(c)}{1-c}=-\frac18\int_0^1
 \frac{1-u^2}{1-(1-c)u^2/2}\,du,\qquad f'(c)\ge1/120 .
$$
The derivative bound holds in the open interval by replacing the squared denominator by one.

Define the probability measure
$$
 d\eta_g(c)=\frac{(1-c)(1+g)}{2(1+g^2-2gc)^{3/2}}\,dc .
$$
It is the HG law weighted by $(1-c)/(1-g)$. Its mean is $(2g-1)/3$ by the first two Legendre moments. The score $\partial_g\log(d\eta_g/dc)$ increases with $c$, its $c$-derivative being $3(1-g^2)/(1+g^2-2gc)^2$. For fixed $g<1$ the derivative of the expectation of $f(c)-c/120$ is its covariance with that score, which is nonnegative since both functions are increasing. Thus
$$
 G(0,a,g)=\int f\,d\eta_g +\sum_{l\ge0} w_l(g)h_l(a),\qquad
 \partial_g\int f\,d\eta_g\ge1/180,                             \tag{3}
$$
where
$$
 h_l(a)=\frac{2l+1}{2}\left[
 \int_0^a M_l(t)M_l(a-t)\,dt-(-1)^l\int_a^\infty M_l(t)^2\,dt
 \right].
$$

## 3. The smooth tail

We show, uniformly in the stated absorption band,
$$
 \sum_{l>72} b_l |h_l(a)|<0.0034 .                               \tag{4}
$$
This also justifies termwise $g$ differentiation of the remainder, since $0\le w_l'\le b_l$ and the estimates below tend to zero as the cutoff increases.

Let $\lambda_l=l(l+1)$ and
$$
 H_k(t)=\sum_{l\ge0}(2l+1)\lambda_l^k M_l(t)^2/2 .
$$
For $t>0$, extend $F_t(u)=e^{-t/u}$ by zero to $-1\le u\le0$. It is smooth. By orthogonality with **Lebesgue measure** on $[-1,1]$ and $\mathcal L=-\partial_u((1-u^2)\partial_u)$,
$$
 H_1(t)=\int_0^1(1-u^2)(F_t')^2\,du=e^{-2t}(1/2+1/(4t)),\qquad
 H_4(t)=\int_0^1(\mathcal L^2F_t)^2\,du=e^{-2t}P(t).
$$
The coefficients of $16P(t)$ in increasing powers from $t^{-7}$ through $t^3$ are
$$
 (496125,992250,970650,618300,288378,105156,31332,7896,1744,192,192).
$$
To check them, apply $\partial_u$ to $u^j F_t$ as $j u^{j-1}F_t+t u^{j-2}F_t$ and integrate each term after squaring via
$$
 \int_0^1 u^{-m} e^{-2t/u}\,du
 = e^{-2t}(2t)^{1-m}(m-2)!\sum_{j=0}^{m-2}(2t)^j/j!\qquad(m\ge2).
$$

Using $b_l\le\lambda_l/2$, Cauchy–Schwarz on the convolution, its symmetry, and $\lambda_l\ge\Lambda=73\cdot74$ gives the upper bound
$$
 \Lambda^{-3/2}\int_0^{a/2}\sqrt{H_1(t)H_4(a-t)}\,dt
   +\frac{1}{2\Lambda^3}\int_a^\infty H_4(t)\,dt .
$$
Under $t=ay^2/2$ the first integrand including the Jacobian becomes
$e^{-a}\sqrt{a(1+ay^2)P(a(1-y^2/2))/2}$. Divide $0\le y\le1$ into sixteen equal intervals. For interval $j$ bound $e^{-a}$ by $e^{-0.8}$, the prefactor $a(1+ay^2)$ by $1.68(1+1.68)$, and the argument in $P$ by $0.8(1-(j/16)^2/2)$ for negative powers and $1.68$ for nonnegative powers. For $t\ge0.8$ the coefficients give $P(t)\le10^6(1+t^3)$. The resulting sum and elementary exponential integral from zero are below $0.003377$ as checked by verify.py.

## 4. Finite prefixes suffice

Define
$$
 S_k(a)=\sum_{l=2}^k b_l h_l(a), \qquad 2\le k\le72 .
$$
The finite calculation in §5 gives
$$
 S_k(j/200)>0.0068-10^{-60},\qquad j=160,\ldots,336.             \tag{5}
$$
We bound the interpolation error independently of the finite calculation. For a complex $z$ in the closed disk of radius $1/4$ about any real $a$ in the band, define each convolution by the straight segment from zero to $z$ and the tail by the ray $z+[0,\infty)$. They are holomorphic in the right half-plane by domination on compact subsets. Write $r=\Re z$, so $r\ge0.55$, $|z|\le2$ and $|z|/r\le3/2$. Let $H_1^*(z)$ use absolute squares. The angular derivative integral gives
$$
 H_1^*(z)=\frac{|z|^2}{r^2}e^{-2r}(1/2+1/(4r)).
$$
Hence $H_1^*(zv)\le(9/4)/v$ for $0<v\le1$, and $H_1^*(z+t)\le(9/4)e^{-2t}$ for $t\ge0$. Cauchy–Schwarz as above yields
$$
 |S_k(z)|\le\frac{|z|}{2}\frac94\int_0^1
             \frac{dv}{\sqrt{v(1-v)}}+\frac12\frac94\int_0^\infty e^{-2t}\,dt
 \le\frac94\pi+\frac9{16}<8.
$$
Cauchy's inequality gives $|S_k''|\le256$. Linear interpolation on the grid has error at most $256/(8\cdot200^2)=0.0008$. Thus all the prefixes exceed $0.00599$.

For $l\ge2$, $w_l'(g)/b_l$ is the weighted average of $g^{j-1}$ with weights $j$ over $1\le j<l$. These ratios start at one and decrease weakly with $l$. Summation by parts writes $\sum_{l=2}^{72}w_l'h_l$ as a convex combination of the prefixes. By (3)–(5),
$$
 \partial_g G(0,a,g)>1/180+0.00599-0.0034>1/125.
$$
The same lower bound with the intermediate strict inequality weakened to a weak one holds at $g=1$ by the $C^1$ extension in [#15527, §7](https://github.com/JRMark-Lab/openphysics/blob/00cb27cc79beaf9ac89bcdbd6b82bd5b2dfd182f/PC-91480/proof.md). This proves (1).

## 5. Replaying the finite certificate

Run the accompanying verify.py with Python and python-flint 0.9.0, assertions enabled. All numerical inequalities use Arb balls at 448 bits with integer or exact decimal inputs. The program checks 71 prefixes at 177 nodes. The smallest computed truncated prefix is enclosed in $(0.00687723283537,0.00687723283539)$. The following formulas specify the certificate independently.

Write $P_l(u)=\sum_j p_j u^j$. For $m=j+1$ use
$$
 \int_0^1 u^j e^{-t/u}\,du =
 \sum_{\substack{n\ge0\\n\ne m}}\frac{(-t)^n}{n!(m-n)}
  +\frac{(-t)^m}{m!}(\mathsf H_m-\gamma-\log t),
$$
where $\mathsf H_m=\sum_{i=1}^m1/i$ and $\gamma$ is Euler's constant. This follows by integration by parts from the exponential integral
$\int_t^\infty e^{-x}\,dx/x=-\gamma-\log t-\sum_{n\ge1}(-t)^n/(n\,n!)$.
The Legendre recurrence gives $\sum |p_j|\le3^l$. Keep powers through 100, including all logarithms. For $0\le t\le1.68$ and $l\le72$, the omitted terms in $M_l(t)$ have absolute sum at most $3^{72}2^{102}/101!<10^{-80}$. Values at zero use limits. Since $|M_l|\le1$, the errors in each product integral on $[0,a]$ are below $6\cdot10^{-80}$. Even after multiplying by the weights and summing both integrals over all 71 indices the prefix error is below $10^{-60}$.

For the infinite tail in $h_l$ subtract the finite square integral from
$$
 \int_0^\infty M_l(t)^2\,dt =
 \sum_{i,j}p_i p_j\frac{F_i+F_j}{i+j+3},\qquad
 F_i=\int_0^1\frac{v^{i+1}}{1+v}\,dv.
$$
This identity follows by splitting the unit square at its diagonal after integrating over $t$. Use $F_0=1-\log2$ and $F_i=1/(i+1)-F_{i-1}$.

For the products of truncated series put $t=av$, $n=i+j+1$. The square integral needs $\int_0^1 v^{n-1}(\log v)^d\,dv=(-1)^d d!/n^{d+1}$ for $0\le d\le2$. In the convolution the base integral of $v^i(1-v)^j$ is $i!j!/n!$. Its normalized log moments are
$$
 \mathbb E\log v=\mathsf H_i-\mathsf H_n=X,\quad
 \mathbb E\log(1-v)=\mathsf H_j-\mathsf H_n=Y,\quad
 \mathbb E[\log v\log(1-v)]=XY-\pi^2/6+\sum_{r=1}^n r^{-2}.
$$
These follow by differentiating the beta integral. The script collects each prefix increment in three polynomials of $a$ multiplying $1,\log a,(\log a)^2$ and evaluates them on the grid.

## 6. Positive scattering depth

In the depth-angle $L^2$ space with total mass one, let $B$ be the inverse of $\mu\partial_x+a$ with zero inflow. The energy inequality gives $\|B\|\le1/a$. Write $I_0$ for the ballistic field. Then $\|I_0\|\le1$ and
$$
 I_s=(1+sBD)^{-1}I_0,\qquad A(s)=2a\langle 1,I_s\rangle .
$$
The HG eigenvalues give $\|D\|\le1$, $\|\partial_g D\|\le1/(1-g)$ (use $lg^{l-1}\le w_l$), and $\|D/(1-g)\|\le1/(1-g)$ with derivative norm at most $(1-g)^{-2}$. In each term $(BD)^n/(1-g)$ put the scalar denominator on one $D$. Its $g$ derivative has norm at most $n a^{-n}/(1-g)^2$ by the product rule. The Neumann series differentiated in $s,g$ converges locally uniformly for $s<a$, $g<1$. For $x=s/a$ it gives
$$
 |\partial_g G(s,a,g)-\partial_g G(0,a,g)|
 \le \frac{a}{(1-g)^2}\sum_{n\ge2} n^2 x^{n-1}
 =\frac{a}{(1-g)^2}\left[\frac{1+x}{(1-x)^3}-1\right].
$$
In (2), $x\le0.001875$, so the bracket is at most $5x$. The difference is at most $0.0075$. This proves (2) by (1).

This draft and its certificate were prepared with OpenAI Codex.
