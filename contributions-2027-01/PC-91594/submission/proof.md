# A quantitative agreement estimate for near-optimal stellar maps

This is a partial result on [PC-91594](https://openrsi.foundation/openrsi-physics/commons/p/PC-091594/), using [the proposal](https://github.com/OpenRSI-Foundation/physics-commons/issues/15676). Write $B=\{|z|<s\}$, $s=\sqrt{2/3}$, $c=1/\sqrt3$. Let $T$ integrate the perturbation $g$ against the three kernels $(n\cdot d(t))_+(1,n\cdot e(t),n\cdot f(t))/\pi$ in the proposal, in spherical area. Feasible maps satisfy $|g|\le1$ and $Tg=A y$, where $y(t)=(0,-\sin t,c\cos t)$ and $A\ge0$. Write $A_*$ for the maximum.

**Theorem.** There exist a real integrable $k$ on the belt and one phase $t_*$ such that:

1. For **every** feasible $g$, even a near optimizer,
$$
 \int_B |k|\,|g-\operatorname{sign} k|\,d\Omega\le A_*-A .
$$
2. Every neighborhood in $B$ of every point of the limb $n\cdot d(t_*)=0$ has positive integral of $|k|$.

In particular, in each such neighborhood there is a fixed measurable set $E$ of positive area and a finite $C_E$ such that any two feasible maps satisfy
$$
 \int_E |g_1-g_2|\,d\Omega\le C_E(2A_*-A_1-A_2).
$$
Take a positive-measure level set $|k|\ge1/C_E$ inside the neighborhood. The same subset works for all pairs and all amplitudes. Thus agreement of maximizers there comes with a linear stability estimate. No value or trace is assigned to a map on a null curve.

**Relation to other work.** [Zhang and Cui](https://github.com/DelicateNorman/constant-flux-false-orbit/blob/6eb88a9b6b1d4d89f0e4d6385232bdaa543c460a/proof.md) prove cap agreement and $A_*<1/4$. [#15995](https://github.com/OpenRSI-Foundation/physics-commons/issues/15995) gave an [exceptional-set estimate](https://github.com/gitchw/physics-commons-contributions/blob/d08661c10cdf29fbd98394c285eafb868174854a/pc91594/proof.md) for exact optimizers via phase tiling. [#16019](https://github.com/OpenRSI-Foundation/physics-commons/issues/16019) has since reduced the possible exceptional area for **exact** maximizers to less than $0.123171$ of the belt. We make no priority claim for the qualitative limb constraint or for improving the area bound for exact maximizers. Our result concerns quantitative control of near optimizers and the localization of arbitrary perturbations. We use the strict amplitude bound from Zhang and Cui, independently of the tiling argument.

**Additional result.** Combining the dual weight with the geometric lemmas of #15995 gives [linear control on one fixed set of area greater than three quarters of the belt](area.md). This refinement depends on those lemmas. The proof below is independent of them.

## Localizing all belt signals

Let $T$ take a bounded real belt perturbation to its three *linear* responses, extending by zero outside the belt. If $S\subset B$ is open and every phase is a limb phase of some point of $S$, I claim every $Tg$ can be realized by a bounded perturbation supported in $S$ in the sense of vanishing almost everywhere off $S$. Its norm is at most $C_S\|g\|_\infty$. The constant may grow with $S$ shrinking.

Use the visibility endpoints $u=\lambda-\alpha(z)$ and $v=\lambda+\alpha(z)$ of the original proof, with $\alpha=\arccos(-cz/(s\sqrt{1-z^2}))$. Work on $u<v<u+2\pi$ modulo joint shifts by $2\pi$. Put $\delta=(v-u)/2$, $D=(c^2+s^2\cos^2\delta)^{1/2}$. Then
$$
n(u,v)=D^{-1}(c\cos((u+v)/2),c\sin((u+v)/2),-s\cos\delta).
$$
Area has a bounded smooth density in these coordinates, bounded below on compact interior rectangles. At either endpoint $t$ put $x=n\cdot e(t)$ and $y=n\cdot f(t)$. At $u$ these are $(c\sin\delta,\cos\delta)/D$, and at $v$ change the sign of the first entry. Write $\Phi_t=(x,y,x^2,xy,y^2)$ evaluated on this $n$.

For three smooth periodic test functions on the observations, the resulting adjoint kernel on the belt is an integral over $[u,v]$ of a linear plus a quadratic form in $n$, with coefficients depending only on time. This follows by removing the positive part on the visible interval. Taking periodic primitives of the zero-mean coefficients, and keeping the mean separately, shows that every such kernel has the form
$$
L(b,R)=b(v)\cdot\Phi_v-b(u)\cdot\Phi_u+(v-u)R(n).
$$
Here $b$ is a periodic five-vector and $R$ a fixed linear plus quadratic form. Indeed at either endpoint $n$ belongs to the plane spanned by $e(t),f(t)$, so the restriction of the primitive uses the same five coefficients at each occurrence of that endpoint. Constants such as $1/\pi$ are absorbed. We enlarge the domain to the Banach space $X=L^1(\mathbb T;\mathbb R^5)\oplus\mathbb R^9$ of such coefficients. The full map into $L^1(B)$ is bounded.

**Restriction estimate.** Choose finitely many lifted open rectangles with closures in $S$ whose designated endpoint intervals cover the phase circle. This is possible by compactness and the hypothesis on $S$. Either endpoint can be designated on each rectangle. Let $H$ be the restriction of $L$ to their disjoint list with the sum of the rectangular $L^1(du\,dv)$ norms. We prove
$$
\|L(b,R)\|_{L^1(B)}\le C\|H(b,R)\|\le C'\|L(b,R)\|_{L^1(S)} .
$$
The second inequality follows from the density bounds and finite multiplicity.

For the first, on a rectangle $I\times J$ with $u$ designated, multiply the equation for $L$ by $\Phi_u$ and integrate over $J$. The Gram matrix $\int_J\Phi_u\Phi_u^T\,dv$ is uniformly invertible on $\overline I$. Indeed for fixed $u$ the tangent coordinates traverse an open arc of the unit circle as $v$ varies, and the five restricted functions are independent there by trigonometric polynomial uniqueness. Its inverse is real analytic locally in $u$. Solving for $b(u)$ now expresses it as a bounded map of the rectangular data plus an integral of $b(v)$ against a real analytic kernel and a finite-dimensional term in $R$. The analytic assertion follows from the explicit formulas, which extend to a common complex neighborhood of the compact rectangle using the positive square root on the real domain. The integral map is compact into continuous functions on $\overline I$ by uniform boundedness and equicontinuity on the unit ball. Interchange $u,v$ for the other orientation.

Using a partition of unity on the designated intervals and retaining $R$ via a finite-rank term gives
$$
I_X=P H+K,\qquad P\text{ bounded},\quad K\text{ compact}.
$$
In particular $\operatorname{dist}(a,\ker H)\le C\|Ha\|$ for $a\in X$. Otherwise normalize distances to one and subtract kernel vectors to obtain a bounded sequence with images tending to zero. The identity gives a subsequence converging to a vector in the kernel, a contradiction.

If $Ha=0$, the local integral formulas give analytic representatives of $b$ on the designated intervals. They agree on overlaps since they agree almost everywhere. Thus $La$ is analytic on the connected lifted strip and vanishes there by the identity theorem, since it vanishes almost everywhere on any one rectangle. Hence $\ker H\subseteq\ker L$. The distance estimate and boundedness of $L$ prove the first inequality.

For a given $g$, the functional sending the restriction of an adjoint kernel to its integral against $g$ on the full belt is therefore well defined and bounded on that subspace of $L^1(S)$. Extend it by Hahn–Banach. The representing bounded function on $S$ gives identical responses against every smooth test triple, hence identical responses at every phase by continuity. This proves the localization claim.

## A dual sequence with nonvanishing mean polynomial

For a smooth real test triple $q$ use the unnormalized pairing $\langle q,y\rangle=\int_0^{2\pi}q(t)\cdot y(t)\,dt$. Let $K_q=T^*q$ be the full-sphere kernel. There is a sequence $q_j$ with
$$
 \langle q_j,y\rangle=1,\qquad \int |K_{q_j}|\,d\Omega\longrightarrow A_* .
$$
Indeed the image under $T$ of the unit ball of $L^\infty$ is compact convex in the continuous functions with uniform norm. The kernels vary continuously in $L^1$, giving equicontinuity, and weak-star compactness gives closedness. Separate $(A_*+\epsilon)y$ from this image and normalize the separating measure by its positive pairing with $y$. Its support value on the image is the kernel's $L^1$ norm and lies in $[A_*,A_*+\epsilon)$. Smoothing the measure in phase approximates this pairing and this norm by continuity of the kernels. Renormalize and let $\epsilon$ decrease to zero.

On the belt write $K_{q_j}=L(b_j,R_j)$ as above. Here $R_j$ is the time **average** of the full polynomial integrand with the positive part replaced by $n\cdot d$. The distance estimate for a cover inside $B$ lets us take the coefficients bounded in $X$ by subtracting kernel elements. Such subtraction leaves $R_j$ unchanged. Indeed if $L(b,R)=0$, the analytic argument above applies and the formula extends as a real analytic identity to all real $u,v$ because its denominator stays positive. Replacing $v$ by $v+4\pi$ leaves $n$ and both endpoint functions unchanged, forcing $4\pi R(n)=0$. A linear plus homogeneous quadratic form vanishing on the sphere is zero by separating odd and even parts.

Moreover $R_j$ cannot tend to zero along a subsequence. For $p(n)=n_x$,
$$
 Tp=(2s\cos t/3,-\sin t/4,c\cos t/4).
$$
The hemisphere second moment is $(2\pi/3)I$ and the integral of the normal component times the square of a tangent component is $\pi/4$. Thus
$$
 \int p K_{q_j}\,d\Omega = 1/4+(2s/3)\int q_{j,1}(t)\cos t\,dt .
$$
The left side is bounded in absolute value by $A_*+o(1)<1/4$ for large $j$. The linear coefficient of $n_x$ in $R_j$ is $s/(2\pi^2)$ times the last time integral, so it stays bounded away from zero.

## Recovering a weight without assuming attainment in the dual

Pass to a subsequence with $R_j\to R\ne0$ and $b_j(t)\,dt$ converging weak-star as vector measures on the circle to $\nu$. Write $b$ for the density of its absolutely continuous part and set $k=L(b,R)$. The singular part cannot simply be discarded in a dual feasibility equation. We only need a one-sided inequality.

Use nonnegative smooth even approximate identities $\varphi_\epsilon$ of integral one supported within phase distance $\epsilon$, scaled from a single bump. Average the sphere kernels $K_{q_j}$ over rotations of longitude by $\theta$ with this density. For any feasible $g$ the pairing with each averaged kernel is $A\int\cos\theta\,\varphi_\epsilon(\theta)\,d\theta$. Indeed rotating the integration variable rotates the observed signal by a phase shift, and averaging the target over opposite shifts multiplies it by the cosine. The norm of the averaged kernel is at most the original norm.

In endpoint coordinates both $u,v$ shift by the same angle. Their tangent coordinates stay fixed. For fixed $\epsilon$ the averaged belt kernel therefore converges in $L^1$ to
$$
 k_\epsilon=L(\varphi_\epsilon*\nu,R_\epsilon),
$$
where $R_\epsilon$ is the corresponding rotation average of $R$. Convolution of the bounded measures with a fixed smooth kernel converges uniformly by equicontinuity. Since $|h|-g h\ge0$ everywhere for any real kernel $h$, restricting the deficit to the belt and taking the limit in $j$ gives
$$
 \int_B (|k_\epsilon|-g k_\epsilon)\,d\Omega
 \le A_* - A\int\cos\theta\,\varphi_\epsilon(\theta)\,d\theta.
$$
By differentiation of finite measures, $\varphi_\epsilon*\nu\to b$ almost everywhere, including the zero almost-everywhere contribution of the singular part. The area measure is absolutely continuous in $(u,v)$. Thus $k_\epsilon\to k$ almost everywhere and Fatou proves the asserted inequality. This construction is independent of $g$.

If every phase occurred as an endpoint somewhere in the open complement of the essential support of $k$, the restriction estimate there would imply $k=0$ on the whole belt. The kernel argument would force $R=0$, a contradiction. A missed phase is the required $t_*$. This proves both conclusions. The argument gives no lower bound on $|k|$ throughout the belt and leaves uniqueness undecided.
