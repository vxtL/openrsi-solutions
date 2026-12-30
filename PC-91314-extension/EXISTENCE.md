# Positive arrays with the minimum number of loops at every order

This is a partial answer to [PC-91314](https://github.com/OpenRSI-Foundation/physics-commons/issues/12114). Zhang and Cui [proved](https://github.com/DelicateNorman/short-positive-solenoid/blob/5ae0290e63d85cac99ea0c7f99ee2b5637f1d559/proof.md) the lower count, existence of a length minimizer, and the logarithmic length law with bounded error. We prove attainment of the lower **count** at every order and give explicit, uniform bounds on the length penalty. The distinction matters because a minimum-count array could conceivably be longer than the shortest feasible winding.

## 1. Results

Set $N=n+1\ge2$ and $\ell=(2/\pi)\log N$. A feasible winding is a finite nonnegative Borel measure with axial field
$$
 B(z)=\int (1+(z-x)^2)^{-3/2}\,d\mu(x)=1+O(z^{2N})
$$
at the prescribed center. Write $L(\mu)=\sup_{x\in\operatorname{supp}\mu}|x|$ and $L_n=\inf L(\mu)$ over feasible windings.

**Theorem.** For every $n$ a symmetric feasible array with exactly $N$ distinct positions and strictly positive currents exists. For **every** feasible array $\mu$ on exactly $N$ positions, including asymmetric ones if any,
$$
 \ell-0.79<L_n\le L(\mu)<\ell+1.07.
$$
In particular $0\le L(\mu)-L_n<1.86$ in units of the common coil radius. The lower estimate applies even when arbitrary nonnegative continuous windings are allowed. The theorem leaves open equality with $L_n$ and uniqueness at general order.

The existence part works with $K_\lambda(v)=(1+v^2)^{-\lambda}$ for every $\lambda>0$. Sections 2–4 prove it by deforming the exponent from zero, using the logarithmic kernel at that endpoint. Sections 5–6 concern only $\lambda=3/2$.

## 2. A lower count allowing a quadratic error

Suppose a positive array on $m\ge1$ distinct sites has zero coefficients in degrees $1,\ldots,2N-1$, with a possible exception at degree two. At $\lambda=0$ use the kernel $\tfrac12\log(1+v^2)$ and impose no condition on its constant term. For all these kernels we claim
$$
 m\ge N\quad\text{if the quadratic coefficient vanishes},\qquad
 m\ge N-1\quad\text{otherwise}.
$$

We adapt the meridional index argument of Zhang and Cui, §3. For $\lambda>0$ extend the kernel of a site $x$ to the signed $(z,r)$ plane by averaging
$$
 D^{-\lambda},\qquad
 D=(z-x)^2+r^2+1-2r\cos\theta
$$
against the probability measure proportional to $\sin^{2\lambda-1}\theta\,d\theta$ on $[0,\pi]$. This function is even in $r$, real analytic away from $(x,\pm1)$, and annihilated off the axis by
$$
 \mathcal L=\partial_z^2+\partial_r^2+(2\lambda/r)\partial_r .
$$
Indeed $\sin^{2\lambda-1}\theta\,\mathcal L D^{-\lambda}$ equals $(2\lambda/r)\partial_\theta(\sin^{2\lambda}\theta\,D^{-\lambda-1})$, whose integral vanishes. At zero exponent use the mean of the logarithms of the Euclidean distances to $(x,1)$ and $(x,-1)$. This is harmonic away from these two points.

Let $b$ be the on-axis quadratic coefficient of the weighted sum. Subtract the $\mathcal L$-harmonic polynomial $b(z^2-r^2/(1+2\lambda))$ to obtain $U$. Count the winding of its gradient around small counterclockwise circles.

* Each source contributes $+1$. For positive exponent near $(x,1)$ put $\delta^2=(z-x)^2+(r-1)^2$ and $u=2\sin(\theta/2)$. Then $D=\delta^2+ru^2$ and the angular weight becomes proportional to $u^{2\lambda-1}(1-u^2/4)^{\lambda-1/2}\,du$. The term differentiating $\delta^2$ in the gradient is $-(c+o(1))(z-x,r-1)/\delta^2$ with $c>0$. Indeed on $u\le1$ scale $u=\delta v$ and use integrability of $v^{2\lambda-1}(1+v^2)^{-\lambda-1}$. Differentiating $ru^2$ costs $O(1+|\log\delta|)$, and the part $u\ge1$ is bounded. Reflection gives the other source. At zero exponent the logarithmic singularity has radial gradient directly.
* At an ordinary critical point the first nonconstant homogeneous term of degree $q\ge2$ gives index $1-q$. Such a term exists by real analyticity and the source singularities. Off axis it is planar harmonic, so its angular factor is a sinusoid of frequency $q$. On the axis it is even in $r$. Substituting $\sum_j a_j(z-z_0)^{q-2j}r^{2j}$ into $\mathcal L$ determines all $a_j$ from $a_0$ by
$$
 (2j+2)(2j+1+2\lambda)a_{j+1}=-(q-2j)(q-2j-1)a_j.
$$
In particular $a_0\ne0$. In polar coordinates about $(z_0,0)$ the angular factor is $f(\theta)=P_q(\cos\theta)$, with $P_q$ a polynomial of degree at most $q$. The equation reads
$$
 (\sin^{2\lambda}\theta\,f')'+q(q+2\lambda)\sin^{2\lambda}\theta\,f=0.
$$
The recurrence provides a nonzero solution at every degree. The distinct eigenvalues and integration by parts on $[0,\pi]$ give orthogonality, since $f'$ vanishes at the endpoints. Hence $P_q$ has degree $q$ and is orthogonal to all lower polynomials with weight $(1-t^2)^{\lambda-1/2}$. It has $q$ simple roots in $(-1,1)$, as otherwise multiplication by the product of the factors at its sign changes would contradict orthogonality. Thus both angular factors have $2q$ simple zeros on the full circle. The leading gradient direction is that of $e^{i\theta}(q f+i f')$. The second factor crosses the positive imaginary ray clockwise at the $q$ increasing zeros, with no other crossings of that ray. This proves the index and isolation.

At the origin the axial order forces $q\ge2N$. At large distance the leading gradient is radial for $b=0$ and is dominated by the indefinite quadratic otherwise. Excising small circles about the sources and critical points, all finite in number by the preceding estimates and isolation, gives
$$
 \begin{cases}1& b=0,\\-1& b\ne0\end{cases}
 \ \le\ 2m+1-2N.
$$
This proves the bounds without any symmetry requirement. With $m=N$ and $b=0$ equality excludes all other critical points and forces exact order $2N$ at the center. For $\lambda>0$ the axial derivative then has the sign it has at infinity on each half-line. In particular a normalized such field satisfies $B(s)\le1$ for real $s$.

## 3. Compact deformation

For a symmetric array put $p=\lfloor N/2\rfloor$, $e=N-2p$. Use $p$ ordered pair coordinates $0<t_1<\cdots<t_p<1$, where $t=(1+x^2)^{-1}$, and include $t_{p+1}=1$ only for $e=1$. The orbit variables $w_i>0$ sum to one. The open product domain $\Omega$ of nodes and independent weights has dimension $p+(p+e-1)=N-1$.

Define $C_k^\lambda(u)$ as the coefficient of $s^k$ in $(1-2us+s^2)^{-\lambda}$. For $1\le j<N$ use
$$
 h_{j,\lambda}(t)=-\frac{t^{j-1}}{2\lambda} C_{2j}^{\lambda}(\sqrt{1-t}),
 \qquad F_j=\sum_i w_i h_{j,\lambda}(t_i).
$$
The functions $h$ are polynomials in $t$ continuous through $\lambda=0$, since nonconstant generating coefficients vanish at exponent zero. The generating function gives $h_{1,\lambda}(0)=-(2\lambda+1)/2$ and $h_{j,\lambda}(0)=0$ for $j>1$. At positive nodes the physical orbit currents are $w_i/t_i^{\lambda+1}$, split equally over pairs. Then $F_j$ is the even Taylor coefficient in degree $2j$ divided by $-2\lambda$. At exponent zero it is the corresponding log coefficient by the expansion in $\lambda$. Symmetry supplies the odd equations. At positive exponent normalize the field after solving $F=0$.

There is no zero on $\partial\Omega$. Combine any coincident finite orbits and discard zero weights. Without weight at $t=0$ a boundary point loses at least one physical site, contradicting §2. With positive weight at $t=0$, the first equation requires a positive weight elsewhere. The remaining finite array has at most $N-2$ sites and all required cancellations except possibly the quadratic, also impossible by §2. This holds along every compact exponent interval starting at zero. Thus Brouwer degree at zero is constant in the exponent. We compute its absolute value at the log endpoint.

## 4. The log endpoint

Temporarily allow all ordered positions $x_1<\cdots<x_N$ and use positive log currents $I_i$ of sum one. The log derivative has the form
$$
 R(z)=\sum_i I_i\,\frac{z-x_i}{(z-x_i)^2+1}.
$$
Vanishing of the original Taylor coefficients of degrees $1,\ldots,2N-1$ is equivalent to
$$
 R(z)=\frac{z^{2N-1}}{\prod_i((z-x_i)^2+1)}, \tag{1}
$$
because the common numerator is monic of degree $2N-1$.

Define
$$
 \Psi_i=(2N-1)\arctan x_i-\sum_{k\ne i}\arctan((x_i-x_k)/2),
 \qquad a_i=\pi(i-(N+1)/2).
$$
We show that $\Psi=a$ characterizes the positions in (1). The residues of its right side at the upper poles are
$$
 r_i=\frac{(x_i+\mathrm i)^{2N-1}}
 {2\mathrm i\prod_{k\ne i}(x_i-x_k)(x_i-x_k+2\mathrm i)}.
$$
Their arguments modulo $2\pi$ are $a_i-\Psi_i$. Thus $\Psi=a$ gives positive residues. Partial fractions and the leading $1/z$ at infinity give (1) with $I_i=2r_i$.

Conversely assume (1), so $r_i=I_i/2$. Set
$$
 A(s)=\frac{(s+\mathrm i)^{2N-1}}{\prod_k(s-x_k+2\mathrm i)},\qquad
 \theta(s)=\frac{(N-1)\pi}{2}-(2N-1)\arctan s+
              \sum_k\arctan((s-x_k)/2).
$$
Here $\theta$ is a continuous argument of $A$, tending to $(N-1)\pi$ at negative infinity. On the real line off the sites,
$$
 \Im \frac{A(s)}{\prod_k(s-x_k)}
 =\Im R(s+\mathrm i)=-\sum_k\frac{I_k}{(s-x_k)^2+4}<0.
$$
At $x_i$, $A(x_i)=r_i\prod_{k\ne i}(x_i-x_k)$ is real and nonzero. Taking the finite imaginary part of the last identity at the pole gives
$$
 r_i\theta'(x_i)=-\sum_k I_k/((x_i-x_k)^2+4).
$$
Thus the argument crosses a multiple of $\pi$ downwards at each site and nowhere else. To the left of $x_1$ the sign of $\Im A$ is $(-1)^{N+1}$, so $\theta$ lies between $(N-1)\pi$ and $N\pi$. It follows successively that $\theta(x_i)=(N-i)\pi$, giving the exact branch $\Psi=a$.

At a root of this system, substituting $\theta'$ gives
$$
 \frac{2N-1}{1+x_i^2}=1+
 \sum_{k\ne i}\frac{2(1+I_k/I_i)}{4+(x_i-x_k)^2}.
$$
In particular
$$
 u^\top D\Psi\,u=\sum_i u_i^2+
 \sum_{i<k}\frac{2}{4+(x_i-x_k)^2}
 \left(\sqrt{I_k/I_i}\,u_i+\sqrt{I_i/I_k}\,u_k\right)^2 .
$$
Every root therefore has positive Jacobian determinant.

On the bounded chamber $-M<x_1<\cdots<x_N<M$, $\Psi-a$ points strictly out through each active face for large $M$. On $x_i=x_{i+1}$ the $i$th component exceeds the next by $\pi$. At $x_N=M$ the last component is at least $(2N-1)\arctan M-(N-1)\pi>0$ for large $M$, and reflection handles $x_1=-M$. The straight-line homotopy to $x-x^*$ for an interior $x^*$ preserves these strict inequalities. Thus the degree is one. The signed count of the regular zeros gives exactly one root for every sufficiently large $M$, hence one in the full ordered chamber. Reflection and order reversal preserve the equations, so the positions and the currents are symmetric.

It remains to verify nonsingularity of $F$ at this unique solution. Consider any variation in the ordered positions and normalized currents preserving the log Taylor coefficients through degree $2N-1$ to first order, excluding the constant. Then (1) holds as a rational identity through first order. Indeed the common numerator stays monic and the lower coefficients have zero variation by multiplication of the Taylor series by the moving denominator. Taking residues at the moving poles gives $r_i=I_i/2$ through first order, since the poles are simple and distinct. Vanishing variation of their arguments implies $D\Psi\,\dot x=0$, hence $\dot x=0$, and the residue identity gives $\dot I=0$.

On the symmetric subspace the orbit parametrization is a smooth change of coordinates in the interior. In particular the $w_i$ are proportional to $t_i$ times the normalized orbit currents at exponent zero. The even equations differ from the even log coefficients by a common smooth nonvanishing factor, and odd coefficients vanish identically. The preceding variation argument thus shows the square Jacobian of $F$ has trivial kernel. Its degree at zero has absolute value one. By §3 this persists for every finite positive exponent and forces existence. Degree alone gives no uniqueness at positive exponents.

## 5. A lower length bound for all feasible windings

Return to $\lambda=3/2$. Suppose the support is in $[-L,L]$. Use $a=\pi/2$ and the analytic primitive on $|\Im z|<1$
$$
 P(z)=\int\frac{z-x}{\sqrt{1+(z-x)^2}}\,d\mu(x),\qquad P'=B,
$$
with the positive square root on the real axis. Define $f(\tanh(as))=\Im P(s+\mathrm i)$ almost everywhere by integrating the boundary kernel. This gives a nonnegative integrable function of the transformed coordinate. Indeed for one site the boundary imaginary part is even in the separation $v$, has an integrable singularity $O(|v|^{-1/2})$, and tends to zero at infinity. For $v>0$ its derivative is $\Im(v^2+2\mathrm i v)^{-3/2}<0$.

Writing $w=e^{\pi z}$ and $t=(w-1)/(w+1)=\tanh(az)$, Cauchy integration gives
$$
 P(z)-P(0)=\frac1\pi\int_0^\infty f\left(\frac{u-1}{u+1}\right)
 \left(\frac1{1+u}-\frac1{w+u}\right)du
 =\frac t\pi\int_{-1}^1\frac{f(y)}{1-ty}\,dy .
$$
For detail, apply the Cauchy formula on the slit plane to $(P(\log w/\pi)-P(0))/(w-1)$ for one site. It is bounded near zero, is $O(1/w)$ at infinity, and has only a square-root singularity on the cut. The two boundary values of the primitive are conjugate. Integrate the resulting formula over the compact set of sites by absolute integrability. For $f=1$ the last expression is $z$. Hence $P(z)-P(0)=z+O(z^{2N+1})$ gives equality of the moments of $f(y)\,dy$ and $dy$ through degree $2N-1$.

For real $z$,
$$
 B(z)=\frac{1-t^2}{2}\int_{-1}^1\frac{f(y)}{(1-ty)^2}\,dy .
$$
At $t\ne0$ use the polynomial of degree $N-1$
$$
 p(y)=\frac{1-T_N(y)/T_N(1/t)}{1-ty},
 \qquad \eta=|T_N(1/t)|^{-1}=\frac{2\rho}{1+\rho^2},
 \quad \rho=|\tanh(az/2)|^N,
$$
where $T_N(\cos\theta)=\cos(N\theta)$. The formula for $\eta$ follows from the hyperbolic cosine identity for $T_N$. The integrals of $p^2$ agree for both densities. Comparing them using $1-\eta\le(1-ty)p(y)\le1+\eta$ and the unit field for $f=1$ gives
$$
 \left(\frac{1-\rho}{1+\rho}\right)^4\le B(z)\le
 \left(\frac{1+\rho}{1-\rho}\right)^4,\qquad
 \rho\le\exp(-2N e^{-a|z|}).
$$
The estimate at zero is immediate.

Put $M=\max_{[-L,L]}B$ and $K=K_{3/2}$. For $0\le v\le8$, $K(v+1/4)\le K(1/4)K(v)$ by squaring the underlying distances. For $v>8$ use $K(v+1/4)\le K(v)$. Every unit interval in $v=L-x$ carries mass at most $M/K(1/2)$ by testing the midpoint of its intersection with $[0,2L]$. Splitting at eight gives
$$
 \frac{B(L+1/4)}{M}
 \le K(1/4)+(1-K(1/4))\frac{8^{-3}+1/128}{K(1/2)}
 <0.915 .
$$
Here $\sum_{j\ge8}K(j)\le8^{-3}+\int_8^\infty v^{-3}dv$, $K(1/4)<0.9131$ and $1/K(1/2)<1.4$.

If $L\le\ell-0.79$, then $\rho<0.001$ throughout the support interval and $\rho<0.0094$ at $L+1/4$. The corresponding upper bounds follow by using $\pi>3.14159$ and the degree-31 Taylor polynomial of the exponential as a lower bound at positive arguments in $\exp(2\exp(a h))$, for $h=0.79,0.54$. But then
$$
 \frac{B(L+1/4)}M\ge
 \left(\frac{1-0.0094}{1+0.0094}\cdot\frac{1-0.001}{1+0.001}\right)^4
 >0.92 ,
$$
a contradiction. Apply this to a minimizer, which exists by Zhang and Cui, §2. Alternatively take a weak limit of a minimizing sequence on a common compact interval, using $B(0)=1$ to bound the masses and continuity of the derivative kernels there.

## 6. An upper bound for every feasible array on exactly N sites

Here $B$ comes from any positive feasible array on exactly $N$ sites. By §2, $B\le1$ on the real line, giving a mass bound $1.4$ on every unit interval. Put $F=1-B$. On the upper edge of the strip, off the sites,
$$
 \Re F(s+\mathrm i)>0.31 . \tag{2}
$$
Indeed for $0<|v|\le2/\sqrt3$ the angle gives $\Re K(v+\mathrm i)\le0$. For $2/\sqrt3\le |v|\le3$,
$$
 \frac{|K(v+\mathrm i)|}{K(v)}
 =\left(\frac{(1+v^2)^2}{v^2(v^2+4)}\right)^{3/4}
 \le (100/117)^{3/4}<0.89 ,
$$
since the fraction has its only minimum at $v^2=2$. The real part is at most $0.64$ times the modulus since $\cos((3/2)\arctan(2/3))<0.64$. Beyond three the modulus ratio is at most one and the corresponding real-axis field is at most $2(1.4)(3^{-3}+1/18)<0.26$ by the unit mass bound. This proves (2) since $(1-0.89\cdot0.64)(1-0.26)>0.31$.

The only zero of $F$ in the strip is zero, of order $2N$. To count, follow the upper edge from left to right with small lower semicircle indentations about the singularities. At each site the leading singular power of $F$ is $-3/2$, so the change in argument on the semicircle is $-3\pi/2$ in the limit. The principal arguments on the left and right tend to $-\pi/4$ and $\pi/4$ respectively. By (2) the principal argument works on the straight segments and tends to zero at the two infinities. Thus each indentation subtracts $2\pi$ from the total relative to the principal jumps. The reversed lower path contributes the same by conjugation and the distant vertical contributions tend to zero. The clockwise total is $-4\pi N$. The regular edges admit analytic continuation, and local dominance ensures no missed zeros near singularities or infinity. The zero at the origin accounts for the entire count.

Let $u(z)=\tanh(az/2)$ and $H=F/u^{2N}$. This holomorphic zero-free function is positive on the real line. Since $|u|=1$ on both edges, (2) gives $H(x)\ge0.31$ for real $x$ by the maximum principle on $1/H$, which extends by zero at the singularities and tends to one at both infinities. Choose the analytic logarithm real on the real axis. Its upper-edge imaginary part is
$$
 \phi(s)=\arg F(s+\mathrm i)+2\pi\#\{i:x_i>s\}
          -4N\arctan(e^{-as}).
$$
This follows by lifting from positive infinity using the same indentations and $\arg u(s+\mathrm i)=2\arctan(e^{-as})$. For $L_+=\max_i x_i$,
$$
 \phi(s)\ge(3\pi/2)\mathbf1_{s<L_+}-4N e^{-as}.
$$
On the left at least one site contributes to the count. On the right $\arg F$ is positive since each kernel has negative imaginary part.

The imaginary part of $\log H$ is bounded for each fixed array by the local logarithms and the limits at infinity. It vanishes on the real axis. Its Poisson integral at $x+\mathrm i y$, $0<y<1$, has kernel $\sin(\pi y)/(2(\cosh(\pi v)+\cos(\pi y)))$ against $\phi(x-v)\,dv$, by mapping the upper half-strip to the upper half-plane via $e^{\pi z}$. Differentiation at $y=0$ and the Cauchy–Riemann equations give
$$
 (\log H)'(x)=(P*\phi)(x),\qquad P(v)=(\pi/4)\operatorname{sech}^2(av).
$$
Here $(P*\mathbf1_{s<L_+})(x)=1/(1+e^{\pi(x-L_+)})$ and $\int e^{av}P(v)\,dv=\pi/2$. Integrating to positive infinity gives
$$
 -\log(0.31)\ge-\log H(x_0)
 \ge\tfrac32\log(1+e^{\pi(L_+-x_0)})-4N e^{-a x_0}.
$$
Taking $x_0=\ell+a^{-1}\log(4/3)$ yields
$$
 L_+-\ell\le\frac2\pi\log(4/3)+\frac2{3\pi}(3-\log(0.31))<1.07,
$$
using $\pi>3.14$, $\log(4/3)<0.288$ and $-\log(0.31)<1.172$. Reflection handles the leftmost site. This finishes the length bound.

The proof was developed and checked with OpenAI Codex and AI subagents. The general argument uses no floating-point hypothesis or finite-order certificate.
