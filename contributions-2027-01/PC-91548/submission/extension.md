# Strict uphill delay when angular diffusion grows faster than force

A partial result for [PC-91548](https://openrsi.foundation/openrsi-physics/commons/p/PC-091548/). The original problem of Zhang and Cui asks for strict ordering at every positive parameter triple. Here the external drift is large and the propulsion speed lies in a fixed compact subinterval of $(0,\infty)$. The estimates are uniform over all positive angular diffusivities. They imply strict ordering when $\nu=o(f^{5/4})$.

## Statement

Start at $X_0=0$ and take
$$
dX_t=(f-U\cos\theta_t)\,dt+\sqrt2\,dB_t,\qquad
d\theta_t=\sqrt{2\nu}\,dW_t
$$
with independent standard Brownian motions and an independent uniform initial angle. Stop at the first exit $T$ from $(-1,1)$, and put $m_\pm=\mathbb E[T\mid X_T=\pm1]$. Both conditional expectations use the original probability law.

For the scaled parameter $\lambda=\nu/f$, define
$$
C_s=\cos(\theta_0+\sqrt{2\lambda}\,W_s),\quad
J_s=\int_0^s C_b\,db,\quad A=e^{UJ_1},\quad
Z=\mathbb E A,\qquad
K=\frac{U}{Z}\mathbb E[A(2C_1-J_1)] .
$$
The functions $Z,K$ depend on $U,\lambda$. As $f\to\infty$,
$$
\begin{aligned}
\Pr(X_T=-1)&=e^{-f}(Z+O(f^{-1/2})),\\
m_+&=f^{-1}+O(f^{-5/2}),\\
f^2(m_--m_+)&=K+O(f^{-1/2}).
\end{aligned} \tag{1}
$$
All implicit constants can be chosen uniformly over $\lambda\ge0$ and $U$ in the stated compact range. Moreover
$$
K\ge U^2 e^{-U}\int_0^1 b e^{-\lambda b}\,db
\ge \frac{U^2 e^{-U-1}}{2(1+\lambda)^2}. \tag{2}
$$
Consequently the gap is asymptotic to $K/f^2$ and positive whenever $\nu=o(f^{5/4})$. In particular this covers every bounded ratio $\nu/f$. At $\lambda=0$ the coefficient reduces to $U I_1(U)/I_0(U)$ with the usual modified Bessel functions. The error in (1) can exceed the lower bound in (2) at arbitrarily large $\lambda$. The universal assertion therefore remains open in this argument.

## 1. The angular estimate

Use normalized real inner products on the circle. Put $L=\lambda\partial_\theta^2+U\cos\theta$, $u_s=e^{sL}1$, $v_s=-\partial_\theta u_s$, and $g(s)=\mathbb E[A C_s]$. Feynman–Kac, self-adjointness and stationarity give, for $0\le s\le1$ and $r=1-s$,
$$
g(s)=\langle(\cos\theta)u_s,u_r\rangle,\qquad
U g(1)=\langle Lu_s,u_r\rangle
=U g(s)-\lambda\langle v_s,v_r\rangle . \tag{3}
$$
The second identity uses $L1=U\cos\theta$ and integration by parts. Set $w_s=U(\sin\theta)u_s-\lambda v_s$. Differentiating gives
$$
(\partial_s-L)v_s=U(\sin\theta)u_s,\quad v_0=0,\qquad
(\partial_s-L)w_s=2\lambda U(\cos\theta)v_s,\quad w_0=U\sin\theta.
$$

All cosine coefficients of $u_s$ are nonnegative. Indeed, the heat semigroup multiplies each coefficient by a positive number and multiplication by $\cos\theta$ has nonnegative entries on cosine modes. Iteration of the heat equation with the potential inserted by Duhamel's formula gives the assertion. The series converges in every fixed Sobolev space by boundedness of the multiplication operator there and the time-ordered factorial bound. Hence $v_s$ has nonnegative sine coefficients, and its coefficient at $\sin\theta$ is at least $U(1-e^{-\lambda s})/\lambda$, by retaining the first insertion in $u_s$. Here and below use continuous interpretation at $\lambda=0$. On sine modes multiplication by $\cos\theta$ again has nonnegative entries because $\sin(0\theta)=0$. Thus $w_s$ has nonnegative sine coefficients with first coefficient at least $U e^{-\lambda s}$.

By (3) and integration by parts,
$$
U(2g(1)-g(s))
=\langle w_s,v_r\rangle+\langle w_r,v_s\rangle
\ge \frac{U^2}{2\lambda}\left[e^{-\lambda s}(1-e^{-\lambda r})
+e^{-\lambda r}(1-e^{-\lambda s})\right].
$$
The factor $1/2$ is the squared norm of $\sin\theta$. Integrating over $s$ and using $Z\le e^U$ proves the first bound in (2), since the integral after removing $U^2$ equals $[1-(1+\lambda)e^{-\lambda}]/\lambda^2$. Restricting the integral in (2) to $0\le b\le(1+\lambda)^{-1}$ gives the second bound.

We also need an estimate uniform at fast angular rates,
$$
|g(s)-g(1)|\le C |s-1|\qquad(s\ge0). \tag{4}
$$
Feynman–Kac gives $\|u_s\|_\infty\le e^{Us}$ and differentiation with respect to the initial angle gives $\|v_s\|_\infty\le Us e^{Us}$. For $0\le s\le1$, Duhamel's formula with the heat semigroup applied to $U(\cos\theta)v_a+U(\sin\theta)u_a$ improves the second bound to $\|v_s\|_2\le C\min(s,1/\lambda)$. The forcing is odd and uniformly bounded, so heat evolution for time $s-a$ costs at most $e^{-\lambda(s-a)}$ in this norm. Equation (3) now gives (4) on $[0,1]$. For $s\ge1$ the angular Markov property gives $g(s)=e^{-\lambda(s-1)}g(1)$. Integration by parts shows $|g(1)|=|\langle \sin\theta,v_1\rangle|\le C\min(1,1/\lambda)$, proving (4) there as well.

## 2. Exit likelihood and a common-clock comparison

Put $\epsilon=1/f$. To evaluate the rare exit first change the external force to $-f$, leaving the propulsion term unchanged. The likelihood of the original law relative to this reference law up to exit is
$$
\exp\left(fX_T+fU\int_0^T\cos\theta_t\,dt\right).
$$
Indeed the translational drift increment is $2f$ and its variance rate is 2. The Gaussian change of measure at any deterministic horizon gives the formula on exits before that horizon by stopping the density martingale at the bounded stopped time. Monotone convergence for nonnegative exit observables then gives the identity at exit.

Reflect the translational coordinate in this reference experiment. After scaling time by $f$, both experiments can be written in law with new independent standard Brownian motions as
$$
Y_s=s+\sigma\epsilon UJ_s+\sqrt{2\epsilon}B_s,\qquad
S=\inf\{s:|Y_s|=1\},\qquad D=\{Y_S=1\},
$$
where $\sigma=+1$ means the reflected reference law, and $\sigma=-1$ the original law. Put $\delta=S-1$. With subscripts denoting $\sigma$,
$$
\Pr(X_T=-1)=e^{-f}\mathbb E_+[e^{UJ_S};D],\qquad
f m_- -1=\frac{\mathbb E_+[\delta e^{UJ_S};D]}{\mathbb E_+[e^{UJ_S};D]},\qquad
f m_+-1=\mathbb E_-[\delta\mid D]. \tag{5}
$$

Set $a=1-\epsilon U$, $b=1+\epsilon U$, so $a\ge3/4$ eventually. The probability of $D^c$ is at most $e^{-a/\epsilon}$, by comparison with the probability a Brownian motion with drift $a$ and variance rate $2\epsilon$ ever reaches $-1$. For $s\ge3$,
$$
\Pr(S>s)\le\exp(-(as-1)^2/(4\epsilon s)).
$$
These estimates also hold conditional on the entire angular path. Thus $S$ has bounded exponential moments of any fixed order for sufficiently small $\epsilon$. Removing $D^c$ in (5) costs exponentially little by Cauchy–Schwarz. The identity
$$
\delta=-\sigma\epsilon U J_S-\sqrt{2\epsilon} B_S-2\mathbf1_{D^c}
$$
and the stopped Brownian moment inequalities give $\|\delta\|_p=O(\sqrt\epsilon)$ for each fixed $p\ge2$.

For $c>0$ let $\tau_c$ be the first time that $cs+\sqrt{2\epsilon}B_s$ hits $+1$, with no lower wall. Use the same translational path for all $c$, and let $\tau=\tau_1$. These times are independent of the angular process. In particular,
$$
\mathbb E(\tau-1)^2=2\epsilon,\qquad
\mathbb E|\tau-1|^3=O(\epsilon^{3/2}),\qquad
\|S-\tau\|_2=O(\epsilon). \tag{6}
$$
To check these assertions, the first-passage time to height $h>0$ at drift $c$ has mean $h/c$ and variance $2\epsilon h/c^3$, by stopping the Brownian martingale and its square minus time (Gaussian tail bounds justify the stopping). The third absolute moment estimate follows from $\tau-1=-\sqrt{2\epsilon}B_\tau$ and the same moment bounds. On $D$ both $S$ and $\tau$ lie in $[\tau_b,\tau_a]$. At $\tau_b$ the remaining distance for the smaller drift is $(b-a)\tau_b$. By the strong Markov property,
$$
\mathbb E(\tau_a-\tau_b)^2
=\frac{(b-a)^2}{a^2}\mathbb E\tau_b^2+\frac{2\epsilon(b-a)}{a^3}\mathbb E\tau_b
=O(\epsilon^2).
$$
On $D^c$ the bounded fourth moments and exponential probability bound suffice. This proves (6).

## 3. Recovering the gap

Uniformly in $\lambda$, $|J_S-J_1|\le|\delta|$ and $\mathbb E J_1=0$. Hence $\mathbb E_+[e^{UJ_S};D]=Z+O(\sqrt\epsilon)$, and optional stopping gives $\mathbb E_-[\delta]=O(\epsilon^{3/2})$. Conditional on the angular path, $A$ is fixed and $\mathbb E[B_S\mid\text{angular path}]=0$. Thus
$$
\mathbb E_+[\delta A]=-\epsilon U\mathbb E[A J_1]+O(\epsilon^{3/2}).
$$
For the remaining contribution expand the exponential at $J_1$,
$$
\mathbb E_+[\delta e^{UJ_S}]
=\mathbb E_+[\delta A]+U\mathbb E_+[\delta A(J_S-J_1)]+O(\epsilon^{3/2}).
$$
The Taylor error is bounded using $\mathbb E[e^{U(1+S)}|\delta|^3]=O(\epsilon^{3/2})$. Replace $S$ by $\tau$ in both factors $\delta$ and $J_S-J_1$ in the second term. The cost is at most $e^U\mathbb E[|S-\tau|(|S-1|+|\tau-1|)]=O(\epsilon^{3/2})$ by (6). Independence of $\tau$ and the angular motion, followed by (4), now yields
$$
\begin{aligned}
\mathbb E[(\tau-1)A(J_\tau-J_1)]
&=\mathbb E\left[(\tau-1)\int_1^\tau g(s)\,ds\right]\\
&=2\epsilon g(1)+O(\mathbb E|\tau-1|^3).
\end{aligned}
$$
This step avoids any requirement of pathwise uniform angular continuity as $\lambda$ increases. Substitution in (5), with $Z\ge e^{-U}$, proves (1).

## Relation to the original work

[Zhang and Cui's note](https://github.com/DelicateNorman/active-uphill-escape/blob/cdf967daaaec89d997d4d22e6c9ae21a539895cf/proof.pdf) addresses weak propulsion, slow orientation changes at fixed force and a different joint regime around $f=U$. The original problem cites [Tasinkevych, Le and Ryabov](https://arxiv.org/abs/2609.27425) for path reweighting. The finite-ratio limit at fixed propulsion was also obtained in [#15938](https://github.com/OpenRSI-Foundation/physics-commons/issues/15938). The new point is the combination of a uniform error estimate in (1) with a quantitative lower bound in (2), which permits $\nu/f\to\infty$ while $\nu=o(f^{5/4})$. For example, $\nu=f^{6/5}$ at fixed $U>0$ is covered. This lies beyond the bounded-force regime of [#15792](https://github.com/OpenRSI-Foundation/physics-commons/issues/15792) and the $f=O(\sqrt{\nu})$ regime of [#15803](https://github.com/OpenRSI-Foundation/physics-commons/issues/15803). Prepared with OpenAI Codex.
