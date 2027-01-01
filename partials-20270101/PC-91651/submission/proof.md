# An asymptotic length coefficient below four for permutation-invariant quantum codes

Partial solution to [PC-91651](https://github.com/OpenRSI-Foundation/physics-commons/issues/16463). We combine an analytic existence proof for every integer $t\ge1000$ with a finite, reproducible extension down to $t=75$.

**Claim.** For every integer $t\ge75$ there is a two-dimensional subspace of the symmetric subspace of $n$ qubits correcting arbitrary errors on $t$ qubits, with
$$
k=2t,\qquad L=\lfloor t/25\rfloor,\qquad d=k-L,\qquad m=k+1,\qquad n=dm.
$$
Consequently $\limsup N(t)/t^2\le98/25$. This is an upper bound. The exact liminf is not determined.

The target is the upper coefficient 4 in [Zhang and Chen, Eq. (16)](https://arxiv.org/pdf/2612.00683#page=4). We use alternating binomial weights as in the family of permutation-invariant codes introduced by [Ouyang](https://arxiv.org/abs/1302.3247). By taking the spacing slightly smaller than the erasure size, adjacent weights couple. We cancel all these couplings exactly using a periodic phase sequence followed by small corrections.

The [previous Commons contribution](https://github.com/OpenRSI-Foundation/physics-commons/issues/17089) and [Barg](https://arxiv.org/abs/2612.37222) study lower bounds. This note concerns an upper bound.

## 1. Reduction to phase moments

Write $D_w^n$ for the normalized Dicke state of weight $w$. For $b=0,1$ use codewords
$$
\psi_b=2^{-(m-1)/2}\sum_{\substack{0\le i\le m\\i\equiv b\bmod 2}}
\sqrt{\binom mi}\,e^{i_{\rm im}\theta_i}D_{di}^n,
\qquad i_{\rm im}=\sqrt{-1}.
$$
The two words are orthonormal. It suffices to show that on the first $k$ qubits the two reduced states coincide and the cross operator reduces to zero. Permutation invariance then gives scalar compression for every operator supported on at most $2t$ qubits.

For strings of weights $u,v$ on those sites the reduced entry of $|D_w^n\rangle\langle D_{w'}^n|$ is zero unless $w-u=w'-v$, in which case it is
$$
\binom{n-k}{w-u}/\sqrt{\binom nw\binom n{w'}}.
$$
Out-of-range binomials are zero. Since $2d>k$, each same-word reduction receives only equal-weight contributions. For $u=v$ their factors are $(w)_{\underline u}(n-w)_{\underline{k-u}}/(n)_{\underline k}$, where the underline denotes a falling factorial. This is a polynomial in $w$ of degree at most $k<m$. Its alternating binomial sum at $w=di$ vanishes. Thus the two reductions coincide.

Only adjacent weights can contribute across words. For the edge from $di$ to $d(i+1)$ put
$$
A_i=\sqrt{\binom mi\binom m{i+1}\binom{d(i+1)}d\binom{d(m-i)}d}\qquad(0\le i\le k).
$$
Indeed
$$
\frac{\binom{n-d}{w}}{\sqrt{\binom nw\binom n{w+d}}}
=\frac{\sqrt{\binom{w+d}d\binom{n-w}d}}{\binom nd}.
$$
For the actual $k$-site reduction with $v=u+d$ one must further multiply by
$$
\frac{\binom{n-k}{w-u}}{\binom{n-d}w}
=\frac{(w)_{\underline u}(n-d-w)_{\underline{L-u}}}{(n-d)_{\underline L}},
\qquad 0\le u\le L.
$$
The reverse entries are handled by conjugation and swapping the words. Hence it suffices to choose unit phases $q_i$ satisfying for each parity separately
$$
\sum_{i\text{ of that parity}} A_i q_i ((i-t)/t)^j=0 \qquad (0\le j\le L).
$$
Every choice of these edge phases is attainable as $q_i=\exp(i_{\rm im}(\theta_i-\theta_{i+1}))$ by recursion on a path. There is no closing constraint.

## 2. Interpolating the weights

Put $x=i-t$ and normalize by $A_t$. We construct an analytic function $F$ with $F(x)=A_{t+x}/A_t$ at the integers $|x|\le t$. Let $\mathcal S$ be the multiset consisting of all integers from $t+1$ on, all integers from $t+2$ on, and $t+r/d$ for $r=1,\ldots,d$. In $|z|<t+1/d$ put
$$
F(z)=\prod_{s\in\mathcal S}(1-z^2/s^2)^{1/2},
$$
with branches positive at zero. The sum of inverse squares converges, so the product is analytic there. For integer $|x|\le t$ the identity
$$
\prod_{s=a+1}^\infty(1-x^2/s^2)=\frac{(a!)^2}{(a-x)!(a+x)!}\quad(a\ge t)
$$
follows by telescoping. Together the two infinite products in $F^2$ give
$$
\frac{(t!)^2((t+1)!)^2}{(t-x)!(t+x)!(t+1-x)!(t+1+x)!}
=\frac{\binom{m}{t+x}\binom{m}{t+1+x}}{\binom{m}{t}\binom{m}{t+1}} .
$$
The remaining product gives the ratio for the two binomials with lower index $d$, by expanding their $d$ factors. This proves the interpolation identity.

Write $W=\frac12\sum_{s\in\mathcal S}s^{-2}$. For $t\ge75$,
$$
1.9/t\le W\le 2/t.
$$
For the upper bound use the integral test and $d\le2t$. For the lower bound use $2W\ge1/(t+1)+1/(t+2)+d/(t+1)^2$. Thus $F(x)\le e^{-1.9x^2/t}$ on the real interval $[-t,t]$.

## 3. Two interlaced interpolation grids

Fix $p=0$ or $1$. Work only with integers $x=p+2r$ in $[-t,t]$. Start the edge phases at $q_{t+x}=\exp(3\pi i_{\rm im}r/4)$. Choose $G_0$ to be the $L+1$ consecutive points of $p+8\mathbb Z$ whose midpoint lies in $(-4,4]$. Choose $G_1$ the same way in $p+4+8\mathbb Z$. Their midpoints differ by four in absolute value. Both grids lie in $[-a,a]$, $a=4L+4<t$. Initial phases in $G_0$ are real, those in $G_1$ purely imaginary.

Write $\ell_{G,j}$ for the Lagrange cardinal polynomial at node $j$ of $G$, numbered from $0$. Test the imaginary part of the moment functional
$$
P\longmapsto\sum_x F(x)q_{t+x}P(x)
$$
in the basis for $G_0$, and its real part in the basis for $G_1$. Vanishing in the two bases suffices because both span the real polynomials of degree at most $L$. Let $\beta$ bound the largest absolute initial coordinate. Choose $T$ at least as large as all the numbers
$$
1/F(x)\quad (x\in G_0\cup G_1),\qquad
\sum_{x\in H}\frac{|\ell_{G,j}(x)|}{F(x)}
\quad ((G,H)=(G_0,G_1),(G_1,G_0)).
$$

**Fixed-point test.** If $4\beta T<1$, all moments can be made exactly zero. Indeed, at each selected node choose a real transverse coordinate $y_x$ in $[-2\beta,2\beta]$. At a real node replace the original weighted value $\sigma F(x)$ by $\sigma\sqrt{F(x)^2-y_x^2}+i_{\rm im}y_x$ with $\sigma=\pm1$. At an imaginary node use $y_x+i_{\rm im}\sigma\sqrt{F(x)^2-y_x^2}$. The square roots are real since $2\beta T<1$. Each longitudinal change has absolute value at most $y_x^2/F(x)$. The transverse changes contribute the identity matrix in the chosen bases. The longitudinal changes from the opposite grid contribute at most $4\beta^2T$ per coordinate. Sending $y$ to minus the initial coordinates minus these longitudinal contributions is a continuous self-map of the cube, since $\beta+4\beta^2T\le 2\beta$. Brouwer's theorem gives a fixed point. Dividing the modified values by $F(x)$ gives the required phases. The two parities can be treated independently.

## 4. Bounding the starting moments

Assume $t\ge250$, so $a\le0.176t$. Write $z=x+i_{\rm im}y$ and set $h=0.28t$. Choose a positive integer $X$ of parity opposite to $p$ within one of $0.4t$. Use the rectangle $|x|\le X$, $|y|\le h$. It lies in $|z|^2<0.26t^2$. The kernel
$$
K_p(z)=\frac{\pi}{2}\frac{\exp(-i_{\rm im}\pi(z-p)/8)}{\sin(\pi(z-p)/2)}
$$
has residues $q_{t+p+2r}$ at $p+2r$ inside. On the boundary $|K_p(z)|\le4\exp(-3\pi |y|/8)$, by the hyperbolic cosine on the vertical sides and the lower bound $\sinh(\pi h/2)$ for the denominator on the horizontal sides.

Two estimates for the same product are useful. For $u=x/s$, $v=y/s$,
$$
|1-z^2/s^2|^2=(1+v^2)^2-u^2(2-2v^2-u^2).
$$
Since $(1-0.28^2-0.41^2/2)/(1+0.28^2)^2>0.69$, taking logarithms and using $\log(1+w)\le w$ gives
$$
\log |F(z)|\le W(y^2-0.69x^2)\le (2y^2-1.3x^2)/t.
$$
Also $\log|1-w|\le-\Re w+|w|^2/2$ gives
$$
\log |F(z)|\le W(-x^2+y^2+|z|^4/(2t^2))\le (-1.65x^2+2.26y^2)/t.
$$
All decimal constants in the estimates are exact terminating decimals.

Put $B(b)=(bt/8)^L/(\lfloor L/2\rfloor!\lceil L/2\rceil!)$. The absolute denominator of $\ell_{G,j}$ is $8^L j!(L-j)!$. Integrate $K_p F\ell_{G,j}$ around the rectangle and divide by $2\pi i_{\rm im}$.

* On the horizontal sides $|z-x_j|^2\le 2x^2+0.38^2t^2$ for each node $x_j$, since $0.28^2+2(0.176)^2<0.38^2$. Thus the polynomial costs at most $B(0.38)\exp(Lx^2/(0.38t)^2)$. The extra exponent is absorbed by $-1.3x^2/t$. The remaining integrand bound is $4B(0.38)e^{-0.173t}$ since $2(0.28)^2-3\pi(0.28)/8<-0.173$.
* On the vertical sides each distance to a node is at most $0.68t$, using $(0.41+0.176)^2+0.28^2<0.68^2$. The second product estimate gives $4B(0.68)e^{-0.25t}$ for the integrand since $1.65(0.39)^2>0.25$ and $2.26|y|/t\le3\pi/8$.
* For each omitted real node the product $F(x)|\ell_{G,j}(x)|$ is at most $B(0.68)e^{-0.288t}$. Indeed $e^{-1.9u^2/t}(u+0.176t)^L$ is decreasing for $u\ge0.39t$, as is seen by taking its logarithmic derivative. Apply this with $u=|x|$.

The combined lengths are $4X\le1.64t$ horizontally and $4h=1.12t$ vertically. There are at most $t+1$ omitted terms. The residue theorem and the triangle inequality therefore allow
$$
\beta=2t\left[B(0.38)e^{-0.173t}+2B(0.68)e^{-0.25t}\right].
$$
For both grids we can use
$$
F(x)^{-1}\le \exp\left(\frac{2t x^2}{t^2-x^2}\right)
$$
by $-\log(1-u)\le u/(1-u)$ and the upper bound for $W$.

## 5. Uniform conclusion for large sizes

For $t\ge1000$, $a\le0.164t$ permits replacing $0.38$ by $0.365$ throughout the horizontal bound, since $0.28^2+2(0.164)^2<0.365^2$ and $0.04/(0.365)^2<1.3$. The binomial bound $\binom{L}{j}\le2^L$ and $L!\ge(L/e)^L$ give $B(b)\le (b\cdot e\cdot t/(4L))^L$. The function $\lambda\log(be/(4\lambda))$ increases up to $\lambda=0.04$ for the two choices of $b$. Its values there are less than $0.073$ and $0.098$ for $b=0.365$ and $0.68$, respectively. The degree-six Taylor polynomial for the exponential at zero already exceeds $0.365/0.16$ at $0.825$ and $0.68/0.16$ at $1.45$. We can take $\beta=3t e^{-0.10t}$.

The bound on reciprocal weights is now $e^{0.056t}$. In grid units every node of $H$ is a half-integer $u$ between $-1/2$ and $L+1/2$. If $r$ nodes of $G$ lie to its left, then $\prod_{k=0}^L|u-k|\le r!(L+1-r)!$. Each $r$ occurs at most once. Since $\sum_{r=0}^{L+1}\binom{L+1}{r}^{-1}\le3$ and $|u-j|\ge1/2$, for every fixed $j$
$$
\sum_{x\in H}|\ell_{G,j}(x)|\le 6(L+1)\binom Lj.
$$
Thus $T=6(L+1)e^{0.084t}$ suffices. The bound
$$
4\beta T\le72t(0.04t+1)e^{-0.016t}<1
$$
holds at $1000$ and decreases thereafter. This proves the asymptotic assertion without a numerical search.


## 6. Finite verification

For $250\le t<1000$ use the last two bounds of Section 4 and the actual grid sums of Section 3. The [range checker](range_check.py) uses rational arithmetic. It upper bounds each exponential by $(1-x/2^{20})^{-2^{20}}$ for argument $x<2^{20}$, rounding the positive base after inversion and each successive square up to a multiple of $2^{-500}$. The largest computed bound for $4\beta T$ is at $t=250$ and is less than $0.963765$.

For $75\le t<250$ the [direct checker](check.py) evaluates the two moment systems by integer arithmetic. For $S=10^{200}$ it computes $\lfloor S F(x)\rfloor$ by an integer square root of a floored rational. The components of a phase are $0,\pm1,\pm\sqrt 2/2$. Approximating the last magnitude by $\lfloor S\sqrt 2\rfloor/(2S)$ makes the total error per weighted component at most $2/S$. The program sums the signed Lagrange numerators first, then adds the absolute numerator sum times that error. The common denominator can be taken positive because the whole coordinate is bounded in absolute value. In $T$ it uses rounded-down weights on the grids. Both parities satisfy the strict test throughout the range. This completes the finite extension.

Run with standard Python 3.9 or later in this directory.

    python3 -B range_check.py
    python3 -B check.py 200 8
    python3 -OB test.py

See the [range transcript](range.txt). The single-instance command uses the direct test, independent of the contour estimate. Its arguments are $t,L$ with $1\le t\le1000$, $0\le L\le64$, $4L\le t$ and both grids required to fit. An output exponent $b$ certifies $4\beta T\le2^{-b}$ for that parity, with the strict comparison to one checked separately. Failure of this sufficient test is inconclusive. For $t=200$ the length is $157192$ with distance at least $401$. The conclusion is existence with continuous phases. The check does not produce exact phase values or a preparation circuit.

OpenAI Codex assisted with derivation, implementation, testing and review. The argument does not establish the optimum.

