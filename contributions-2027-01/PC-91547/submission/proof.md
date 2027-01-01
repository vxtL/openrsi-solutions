# Periodic trapping at all thresholds beyond a time depending only on the period

Partial solution for [Physics Commons PC-91547](https://github.com/OpenRSI-Foundation/physics-commons/issues/15648). The problem and the reductions below are due to Xinglang Zhang and Zhiqing Cui. We use their [note, §§2 and 4](https://github.com/DelicateNorman/periodic-trap-displacement/blob/644e8c06ca718f574ecd4f01c87ddaba2aa336cf/proof.md) at revision 644e8c0.

## Results

Let the walk wait an independent exponential time of mean $m_i>0$ at site $i$ and then take either unit step with probability $1/2$. The means have period $n\ge 2$ and average one. The initial phase has probabilities $m_i/n$. Write $X_t$ for displacement on the line, $B_t$ for the corresponding displacement with all means one, and
$$
F_k(t;m)=\mathbb E (|X_t|-k)_+^2-\mathbb E (|B_t|-k)_+^2,\qquad
\sigma^2=n^{-1}\sum_i(m_i-1)^2.
$$

**Theorem.** For each $n$ there are constants $\epsilon_n>0$ and $0<a_n<b_n<\infty$ depending only on $n$ such that $F_k(t;m)>0$ for every nonconstant sample of that period, every positive integer $k$, and every $t>0$ satisfying at least one of
$$
\sigma\le\epsilon_n,\qquad t\le a_n,\qquad t\ge b_n .
$$
The short and long time assertions are uniform even as the smallest mean tends to zero.

The proof establishes two stronger statements.

1. For every zero-mean real direction $v$ of mean square one, the coefficient of $\epsilon^2$ in $F_k(t;1+\epsilon v)$ has the form
$$
e^{-t}\sum_{h\ge k+1} d_h\frac{t^h}{h!},\qquad
d_h\ge 0,\qquad d_{k+1}\ge k/2^{k+1}.
$$
This holds at every threshold, without reducing $k$ modulo $n$.

2. For each fixed $n,k$, as $t\to\infty$ one has
$$
\sqrt{2\pi t}\,\frac{F_k(t;m)}{\sigma^2}
=\sum_{j=1}^{n-1}\frac{|\widehat v_j|^2}{\lambda(q_j)}
  \big[k+\cot(q_j/2)\sin(kq_j)\big]+o_{n,k}(1),
\tag{1}
$$
uniformly over all nonconstant samples, where $v=(m-1)/\sigma$, $q_j=2\pi j/n$, $\lambda(x)=1-\cos x$ and $\widehat v_j=n^{-1}\sum_l v_l e^{iq_j l}$. The leading coefficient agrees with Eq. (2) in the proposers' note. The uniform remainder after dividing by $\sigma^2$ is important here.

**Comparison with other solutions.** The principal contribution is the long-time assertion for fixed period and **all thresholds at once**, with the same time cutoff for all positive samples of that period. In particular $k$ may grow proportionally to $t$ while the smallest waiting mean tends to zero. The [proposers' note](https://github.com/DelicateNorman/periodic-trap-displacement/blob/644e8c06ca718f574ecd4f01c87ddaba2aa336cf/proof.md) gives a sample-dependent cutoff. [#15795](https://github.com/OpenRSI-Foundation/physics-commons/issues/15795) gives an explicit uniform cutoff through $k\le\sqrt t$ and an all-time theorem near uniformity. I make no novelty claim for positivity of the second variation or for small contrast. They are included to handle sequences approaching a constant sample. [#15937](https://github.com/OpenRSI-Foundation/physics-commons/issues/15937) treats exterior thresholds under explicit conditions, while [#16643](https://github.com/OpenRSI-Foundation/physics-commons/issues/16643) covers particular slow-site patterns. The present uniform assertion imposes neither restriction, at the expense of a non-explicit time cutoff and dependence on the period.

This leaves the general comparison open outside the indicated regimes.

## 1. An exact two-insertion identity

On the full line let $M=\operatorname{diag}(m)$, $V=\operatorname{diag}(v)$ and $D$ be the homogeneous generator $Df(x)=(f(x+1)+f(x-1))/2-f(x)$. For $s>0$ put $R=(sM-D)^{-1}$ and $R_0=(sI-D)^{-1}$. Brackets denote periodic averaging, $[K]\,(x)=n^{-1}\sum_i K_{i,i+x}$. By the proposers' Eqs. (3)–(5),
$$
\mathcal L_t F_k(s)=
\frac{[R-R_0]\,(k-1)-[R-R_0]\,(k+1)}{2s^2}.
$$
Indeed the displacement resolvent is $[MRM]$, and $s^2MRM=sM+D+DRD$. Applying $D^2$ to $(x-k)_+^2$ leaves masses $1/4$ at $k-1$ and $-1/4$ at $k+1$. The reflected half produces the same contribution.

Expand exactly
$$
R-R_0=-s\sigma R_0VR_0+s^2\sigma^2 R_0VRVR_0.
$$
The first term vanishes on averaging. On the cell with normalized inner product $\langle f,g\rangle=n^{-1}\sum_l\bar f_lg_l$ let $A_\theta=I-(e^{i\theta}S+e^{-i\theta}S^*)/2$, where $(Sf)_l=f_{l+1}$. For a periodic kernel, twisting by $e^{i\theta x}$ in the displacement coordinate turns products into products of cell matrices. The constant vector is an eigenvector of $A_\theta$ with eigenvalue $\lambda(\theta)$. Thus the transform in displacement of $[R_0VRVR_0]$ is
$$
(s+\lambda(\theta))^{-2}\langle v,(sM+A_\theta)^{-1}v\rangle .
$$
Inverting in time gives
$$
\begin{aligned}
\frac{F_k(t;m)}{\sigma^2}
 &=\int_{-\pi}^{\pi}\sin(k\theta)\sin\theta
       \int_0^t (t-u)e^{-(t-u)\lambda(\theta)} C_\theta(u)\,du\,\frac{d\theta}{2\pi},\\
C_\theta(u)&=\langle M^{-1/2}v,
 e^{-u M^{-1/2} A_\theta M^{-1/2}} M^{-1/2}v\rangle .
\end{aligned}\tag{2}
$$
All resolvents at positive $s$ are absolutely summable in displacement by the bounded-rate killed-walk representation. The time inversion uses only a convolution and finite-dimensional spectral measures. In particular (2) is continuous at $\sigma=0$ on setting $M=I$, uniformly in the normalized direction $v$ and on compact time intervals.

## 2. Strict positivity of the second variation

At $M=I$ expand $v$ in modes $e^{-iq_j l}$. Each mode enters with weight $|\widehat v_j|^2$. Opposite frequencies have equal weights. For a pair use its common real response $f_{k,q}$, with $0<q\le\pi$ the representative modulo reflection. The same convention works for the single frequency $\pi$.

Write $z=1+s$, $c=\sqrt{z^2-1}$, $r=z-c$, $\ell=1-\cos q$, $A=2c^2+\ell$, $\delta=1-\cos(kq)$ and $\eta=\sin(kq)\sin q$. The free resolvent at displacement $b$ is $r^{|b|}/c$. Since $R_0^2=-\partial_s R_0$, half the difference of its squared-resolvent kernel at $b-1,b+1$ is $b r^{|b|}/c$. Applying this to (2) at $M=I$ yields
$$
\mathcal L f_{k,q}(s)
=\frac1{c^2}\sum_{b\in\mathbb Z}(k-b)\cos(bq)\,r^{|b|+|k-b|}
=r^k\left[
 \frac zc\left(\frac kA+\frac{\eta}{A^2}\right)
 +\frac{\delta}{\ell A}+\frac{\delta(1+\cos q)}{A^2}
\right]. \tag{3}
$$
For detail, after extracting $r^k/c^2$ the terms from $0\le b\le k$ sum to $k/2+\delta/(2\ell)$. The other terms sum to
$$
\sum_{h\ge1}r^{2h}\big[k\cos(hq)+h\delta\cos(hq)+h\sin(kq)\sin(hq)\big].
$$
Use the geometric series and its derivative, with $1-2r^2\cos q+r^4=2r^2 A$, to obtain (3).

We prove that the entire right-hand side of (3) has nonnegative coefficients in $z^{-1}$. Clearly $r=z(1-\sqrt{1-z^{-2}})$ has nonnegative coefficients, as do the final two terms inside brackets. The issue is $\eta<0$.

**Coefficient lemma.** Write $c_i=\binom{2i}{i}/4^i$ and, for $0\le x<1$,
$$
B_m(x)=\sum_{j=0}^m c_{m-j}x^j,\qquad
D_m(x)=\sum_{j=0}^m(j+1)c_{m-j}x^j .
$$
Then $(1-x)D_{m-1}(x)\le2B_m(x)$ for $m\ge1$.

To prove the lemma use $x=(1+y)^{-1}$ with $y\ge0$ and multiply $2B_m-(1-x)D_{m-1}$ by $(1+y)^m$. The result is
$$
\sum_{i=0}^m c_i(1+y)^i\big[2-(m-i)y\big].
$$
The coefficient at $y^h$ is
$$
(h+2)C_h+(h-m-1)C_{h-1},\qquad C_h=\sum_{i=0}^m c_i\binom{i}{h},
$$
where $C_h=0$ outside $[0,m]$. For $0\le h\le m$,
$$
C_h=c_m\binom{m}{h}\frac{2m+1}{2h+1},
$$
by induction on $m$ using $2m c_m=(2m-1)c_{m-1}$. The constant coefficient is positive. For $1\le h\le m$, after division by $C_{h-1}$ the coefficient is
$$
\frac{(h+2)(m-h+1)(2h-1)}{h(2h+1)}-(m-h+1)\ge0,
$$
since $(h+2)(2h-1)-h(2h+1)=2(h-1)$. Continuity covers $x=0$.

Now put $x=\cos^2(q/2)$ and $w=z^{-2}$. Then
$$
\frac z{cA}=\frac w2\sum_{m\ge0} B_m(x)w^m,\qquad
\frac z{c A^2}=\frac{w^2}4\sum_{m\ge0}D_m(x)w^m .
$$
Using $D_{-1}=0$, the coefficient of $w^{m+1}$ in the first term inside brackets in (3) is
$$
\tfrac k2 B_m(x)+\tfrac{\eta}4 D_{m-1}(x).
$$
If $\eta<0$ then $kq>\pi$, and
$$
\frac{|\eta|}{k(1-x)}
=\frac{2|\sin(kq)|\cot(q/2)}{k}
\le \frac{4\min(1,kq-\pi)}{kq}
\le\frac4{\pi+1}<1 .
$$
The coefficient lemma now proves positivity for every $m$. The leading coefficient of (3) at $z^{-k-2}$ is $2^{-k}(k/2+\delta/(2\ell))\ge k/2^{k+1}$. Every series converges for $z>1$, and $z^{-h-1}$ is the transform of $e^{-t}t^h/h!$. Termwise inversion is justified by positivity and convergence, with the factorial ensuring continuity on compact time sets. Summing the modal weights, which total one, proves the first strengthened statement.

## 3. Uniform large times

Here $n,k$ are fixed and all implicit constants can depend on them. Only $\|M\|\le n$, $\langle1,M1\rangle=1$, $\|v\|=1$ and $\langle1,v\rangle=0$ are needed for the uniform estimates. In particular no bound on $\|M^{-1}\|$ enters them.

For almost every $\theta$, $A_\theta$ is positive definite and
$$
\int_0^\infty C_\theta(u)\,du=\langle v,A_\theta^{-1}v\rangle,\qquad
\int_0^\infty u C_\theta(u)\,du=\langle A_\theta^{-1}v,M A_\theta^{-1}v\rangle . \tag{4}
$$
The function $C_\theta$ is nonnegative by spectral decomposition. Use small disjoint arcs about the $q_j$ on the circle. Write $J_\theta(t)$ for the inner integral in (2).

### The arc about zero

Both quantities in (4) are bounded uniformly here, since the only potentially singular eigenvector of $A_\theta$ is the constant vector. Write $g_\theta=\langle v,A_\theta^{-1}v\rangle$ and extend it continuously through zero. Then
$$
g_\theta=\sum_{j\ne0}\frac{|\widehat v_j|^2}{\lambda(\theta-q_j)},\qquad
g_\theta=g_0+O(|\theta|).
$$
We may replace $J_\theta(t)$ by $t e^{-t\lambda(\theta)}g_\theta$ in the integral over this arc with error $O(t^{-1})$. Indeed for $u\le t/2$, the change in the kernel $r e^{-r\lambda(\theta)}$ between $r=t-u$ and $r=t$ is at most $C u e^{-t\lambda(\theta)/4}$. For $u>t/2$ use the bound $C/\lambda(\theta)$ on both kernels (extending the first by zero when $u>t$), and (4) to bound that mass by $C/t$. Multiplication by $|\sin(k\theta)\sin\theta|\le C\theta^2$ gives the claimed integral error. Gaussian scaling $\theta=y/\sqrt t$ now gives, from the arc,
$$
\frac{k g_0+o(1)}{\sqrt{2\pi t}},
$$
uniformly in the sample. The bound $\lambda(\theta)\ge c\theta^2$ on the arc supplies an integrable Gaussian majorant after scaling.

### The other arcs

Fix $j\ne0$ and write $\theta=q_j+x$, $d=\lambda(x)$. For $0<|x|$ sufficiently small and $e_j(l)=e^{-iq_j l}$ we have
$$
A_\theta^{-1}=d^{-1} e_j e_j^*+B,\qquad \|B\|\le C,
$$
where stars refer to the normalized cell inner product. Consequently
$$
T=M^{1/2}A_\theta^{-1}M^{1/2}
=d^{-1} uu^*+M^{1/2}BM^{1/2},\qquad u=M^{1/2} e_j,\qquad \|u\|=1.
$$
The top eigenvalue $\Lambda$ equals $d^{-1}+O(1)$, and all others are at most $C$ by the min-max principle. Choose the associated unit eigenvector $U$ with $\langle u,U\rangle\ge0$. Projection orthogonal to $u$ gives $\|U-u\|=O(d)$. To avoid multiplying this error by an uncontrolled inverse of $M$, use the eigenvector equation to write
$$
M^{-1/2}U=\frac{\langle u,U\rangle}{d\Lambda}e_j+
 \Lambda^{-1} B M^{1/2}U=e_j+O(d).
$$
Thus, with $\mu=\Lambda^{-1}=d+O(d^2)$, the slow term of $C_\theta(r)$ is $\alpha e^{-\mu r}$, where $\alpha=|\widehat v_j|^2+O(d)$. Its remaining terms are nonnegative sums of exponentials with rates at least a fixed $c>0$. Their total integral is uniformly bounded by (4), since
$$
\langle v,A_\theta^{-1}v\rangle-\alpha\Lambda
=d^{-1}|\widehat v_j|^2+O(1)-\alpha\Lambda=O(1).
$$
In particular their integral from $t/2$ onwards is $O(e^{-ct/2})$. Shrink the arcs so that $\lambda(\theta)$ and $\lambda(\theta)-\mu$ are bounded below by a positive constant. Splitting the convolution at $t/2$ for the fast terms, and integrating the slow term, gives
$$
J_\theta(t)=\frac{\alpha e^{-\mu t}}{(\lambda(\theta)-\mu)^2}+O(e^{-c' t}).
$$
Outside all arcs the same fast-term estimate follows directly from bounded $\|A_\theta^{-1}\|$ and (4). The point $x=0$ can be omitted in the integration.

Under $x=y/\sqrt t$, we have $\mu t=y^2/2+O(y^4/t)$ on bounded sets and $\mu\ge c x^2$ on the arc. The resulting contribution is
$$
\frac{1}{\sqrt{2\pi t}}\left[
\frac{|\widehat v_j|^2\sin(kq_j)\sin q_j}{\lambda(q_j)^2}+o(1)\right].
$$
All remainders are uniform, by the stated estimates on bounded $y$ and a common Gaussian majorant on the tails. Summation proves (1).

The bracket in (1) is positive. Indeed reduce $q_j$ by reflection to $(0,\pi]$. A negative sine term requires $kq_j>\pi$, when $\cot(q_j/2)\le 2/q_j<2k/\pi$. The coefficient in (1) is therefore at least $k(1-2/\pi)/2$. This proves uniform long-time positivity for fixed $n,k$.

## 4. Short times, and completing the small-contrast argument

Use first $1\le k<n$. On any compact set with all $m_i$ bounded away from zero, $F_k(t;m)$ is analytic in the parameters locally near $t=0$. This follows, for instance, from uniformization at a fixed rate larger than all jump rates on the compact set. Terms indexed by $j$ events have at most $j^2$ payoff and at most geometric growth in a complex neighborhood of the parameters, so the factorial in uniformization ensures normal convergence there. Translation symmetry forces the first parameter derivative at the constant sample in any mean-zero direction to vanish. Thus after writing $m=1+\sigma v$, the function $F_k/\sigma^2$ extends analytically through zero contrast.

The leading term of $F_k(t;m)$ is
$$
\frac{t^{k+1}}{2^k(k+1)!}
\left[\frac1n\sum_i\prod_{j=1}^k m_{i+j}^{-1}-1\right].
$$
Indeed the first contribution requires $k+1$ steps all in one direction. The initial factor $m_i$ cancels the first jump rate. By AM–GM the bracket is at least $\exp(-k n^{-1}\sum_i\log m_i)-1\ge k\sigma^2/(2n^2)$, using $(-\log x)''\ge n^{-2}$ for $0<x\le n$. This and the analytic expansion give uniform short-time positivity on the indicated compact sets.

Let $m_*=\min_i m_i$. Along the first $k+1$ steps insist on moving right and on each waiting time being at most $t/(k+1)$. Once displacement $k+1$ has been reached, the conditional expected payoff at time $t$ is at least one, by the martingale property of displacement and convexity. Since $1-e^{-x}\ge x/(1+x)$, the resulting lower bound on the sample payoff $Y_k(t;m)$ is
$$
Y_k(t;m)\ge\frac{1}{n 2^{k+1}}
 \frac{m_i}{t+(k+1)m_i}
 \prod_{j=1}^k\frac1{t+(k+1)m_{i+j}}\ t^{k+1}. \tag{5}
$$
For $0<t<1$ with $m_*<1$, choose $i$ just before a crossing from $m_i\ge\sqrt{\max(t,m_*)}$ to $m_{i+1}<\sqrt{\max(t,m_*)}$. Such a crossing exists by periodicity. The first ratio is bounded below by $1/(k+2)$, and the $j=1$ denominator tends to zero as $t,m_*\to0$. Every other denominator is bounded above by $1+n(k+1)$. Since the homogeneous payoff is $O_k(t^{k+1})$, a failing sequence with $t\to0$ and $m_*\to0$ is impossible. Compactness then proves the uniform short-time assertion for these finitely many $k$.

Write $\nu_Q$ for the first-passage law to positive displacement $Q$ from a uniform phase, and use a superscript $0$ for homogeneous quantities. For $Q$ a positive multiple of $n$, the proposers' §4 gives
$$
\begin{aligned}
Y_Q(t;m)&=\mathbb E (t-T_Q)_+,\qquad T_Q\sim\nu_Q,\\
Y_{Q+r}(t;m)&=(\nu_Q*Y_r)(t),\\
F_{Q+r}(t;m)&=(\nu_Q*F_r)(t)+(\nu_r^0*F_Q)(t),\qquad r\ge1 .
\end{aligned}\tag{6}
$$
Here $Y_k=F_k+Y_k^0$ and convolution is over $[0,t]$. To recall the reductions, the transform of $Y_k$ is $([R]\,(k-1)-[R]\,(k+1))/(2s^2)$. A first passage through a whole period contributes the same factor from every phase because it multiplies one transform for each successive edge. For a whole number of periods this gives $\mathcal L Y_Q=\mathcal L\nu_Q/s^2$ by the adjacent-site identity in §4. In the homogeneous case $\mathcal L Y_r^0=\mathcal L\nu_r^0/s^2$ for every $r$. These formulas give (6). Jensen's inequality for the clock, strict at every positive time in a nonconstant sample, gives $F_Q>0$ as in the original note. All first-passage laws give positive mass to each open positive interval.

The short-time result now extends to all thresholds. For $1\le k<n$, Sections 2 and 3 and the short-time result give positivity at every positive time for sufficiently small nonzero $\sigma$. Indeed the remaining time interval is compact, the directions $v$ form a compact sphere, and (2) is continuous at zero contrast with strictly positive limiting value. Choose a common $\epsilon_n$ for these finitely many thresholds. Equation (6) extends this conclusion to every $k$.

## 5. Uniform long times with moving thresholds

Suppose a failing sequence has $t\to\infty$. By Section 4 we may assume $\sigma\ge\epsilon_n$. After passage to subsequences the samples converge to a nonconstant vector of nonnegative means of average one. Also $k=Q+r$, with fixed $1\le r<n$ and $Q=qn$ a multiple of $n$ tending to infinity, since fixed thresholds and multiples of the period are settled. There are three cases for the limiting ratio $k/t$.

### Sublinear thresholds

The law $\nu_Q$ has a density $g_Q$ with
$$
g_Q(y)/y^{Q-1}\quad\text{nonincreasing for }y>0. \tag{7}
$$
In fact the first-passage density from $i$ to $i+1$ is the probability of being at $i$ at time $y$ before absorption at $i+1$, multiplied by $1/(2m_i)$. The killed generator on the left half-line is self-adjoint and nonpositive in the weighted space with weights $m_l$, so this diagonal kernel is a positive mixture of decaying exponentials by the spectral theorem. In particular the one-step density is nonincreasing. By the strong Markov property we convolve $Q$ such densities. Scaling the convolution simplex by $y$ proves (7), which also survives phase averaging.

By (1) choose $L,c>0$, independent of the sample in this sequence, so $F_r(v;m)\ge c/\sqrt v$ for $v\ge L$. On $0\le v\le L$ we have $F_r(v;m)\ge-L$ since $Y_r^0(v)\le v$. Choose $A>L$ large enough that $\int_L^A c/\sqrt v\,dv>2L^2$. For $0\le u\le L\le v\le A<t$,
$$
g_Q(t-v)\ge (1-A/t)^{Q-1}g_Q(t-u).
$$
If $Q/t\to0$ the factor tends to one. Hence in $\nu_Q*F_r$ the contribution from $[L,A]$ in the argument of $F_r$ eventually exceeds in magnitude any negative part on $[0,L]$, by comparing with $\sup_{0\le u\le L}g_Q(t-u)$. The rest is nonnegative. Equation (6) gives the contradiction.

### A positive finite ratio

Suppose $t/q\to a\in(0,\infty)$. Write $h_m(s)=\mathbb E e^{-s T_n}$ for one period and $h_0$ for the homogeneous transform. We include the limiting nonnegative sample $m^\circ$ by using the clock representation of $T_n$. Namely, follow a simple symmetric walk to its first hit of $n$, with independent mean-one exponential holds. Multiply each hold by the corresponding mean, starting from a uniform phase. The walk makes finitely many steps almost surely, so this yields a finite random time even at the boundary of the simplex. For $s>0$ the transform and its first two derivatives converge along the sequence by bounded convergence.

There is strict inequality $h_{m^\circ}(s)>h_0(s)$ for all $s>0$. Conditional on the operational path and its holding times, the average over phases is the homogeneous time. Jensen is strict with positive probability because, on a straight path with one hold dominating all the others, the clocks of different phases disagree. For each sample $\nu_Q$ is a convolution of $q$ copies of $\nu_n$ by the phase-independence in (6).

For the limiting law, the tilted mean $a(s)=-(\log h_{m^\circ})'(s)$ decreases continuously and strictly from infinity to zero as $s$ increases from zero to infinity. Its derivative is minus the tilted variance. The unweighted mean is infinite by averaging clocks over phases and using the infinite expected hitting time of simple walk. The essential infimum is zero by straight paths with arbitrarily small holds. These facts give the endpoint limits by monotone convergence at zero and concentration of exponential tilts at the essential infimum at infinity.

Choose $s_0$ with $a(s_0)=a$. Since $\log h_{m^\circ}(s_0)>\log h_0(s_0)$, we may take $s>s_0$ sufficiently close and $\delta>0$ sufficiently small that
$$
a(s)+\delta<a,\qquad
\log h_{m^\circ}(s)+s(a(s)-\delta)>\log h_0(s_0)+s_0a.
$$
Under the $s$-tilt of each one-period law, $T_Q/q$ belongs to $[a(s)-\delta,a(s)+\delta]$ with probability tending to one. This follows from the convergence of the tilted means and bounded tilted variances and Chebyshev's inequality. Undoing the tilt, the probability of this event has lower exponential rate per period at least $\log h_{m^\circ}(s)+s(a(s)-\delta)$.

On that event $t-T_Q\ge1$ eventually. The sample payoff $Y_r(v;m)$ is uniformly bounded below by a positive constant for $v\ge1$ by (5) at time one, starting at a largest mean, and by convexity of the payoff along a martingale. Equation (6) now gives the same lower exponential rate for $Y_k(t;m)$. Meanwhile $Y_k^0(t)\le t\Pr(T_Q^0\le t)\le t e^{s_0t}h_0(s_0)^q$. Its upper rate is strictly smaller.

### Superlinear thresholds

If $k/t\to\infty$, choose a fixed $\eta>0$ so small that for all sufficiently late samples,
$$
n^{-1}\sum_i\log(m_i+\eta)\le-c<0.
$$
This follows by strict concavity at the limiting nonconstant sample if positive, and by divergence to $-\infty$ if it has a zero entry. Start at a phase with mean at least one. Require $k+1$ positive steps completed by time $t$. We obtain a lower bound on their probability by increasing all holding means to $m_i+\eta$. Integrating the joint density of these independent waiting times over their sum at most $t$ gives
$$
Y_k(t;m)\ge \frac{1}{n}\frac{(t/2)^{k+1}}{(k+1)!}
 e^{-t/\eta}\prod_{j=0}^k(m_{i+j}+\eta)^{-1}
 \ \ge\ c'\frac{(t/2)^{k+1}}{(k+1)!} e^{ck-t/\eta},
$$
using the conditional payoff argument of (5) and complete periods in the product. On the other hand summing homogeneous backsteps bounds $\Pr(B_t=l)$ by $(t/2)^l\exp(t^2/(4(l+1)))/l!$ for $l\ge1$. Summing the payoff for $l\ge k+1$ and its reflection gives
$$
Y_k^0(t)\le C\frac{(t/2)^{k+1}}{(k+1)!}\exp(t^2/(4(k+2))),
$$
since $t/(2(k+2))\to0$. Both $t$ and $t^2/(k+2)$ are $o(k)$. This rules out the last case and finishes the theorem.

Prepared locally with OpenAI Codex. The proof and checks have not undergone external peer review.
