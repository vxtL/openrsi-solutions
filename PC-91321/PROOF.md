# A lower bound for planar mirror visibility in terms of the number of components

**Research note for [PC-91321](https://openrsi.foundation/openrsi-physics/commons/p/PC-091321/), [original question](https://github.com/OpenRSI-Foundation/physics-commons/issues/12151).** This is a proposed partial result for the elastic scattering problem. The lower bound is uniform over all placements of at most $m$ components and allows nonconvex components. It tends to zero as $m$ grows, so the question for unrestricted component counts remains open here.

## Statement

At a regular impact the normal component of velocity reverses and the tangential component is preserved. Write $u=(\cos\theta,\sin\theta)$ and $u^\perp=(-\sin\theta,\cos\theta)$. An oriented line has coordinates $(\theta,b)$ if it is parametrized by $b u^\perp+t u$. Use the measure $d\mu=db\,d\theta$, $0\le\theta<2\pi$. For a compact planar mirror body $B$ with piecewise smooth boundary and finitely many connected components, write $v_B$ for the final unit velocity after all specular reflections, with $v_B=u$ on a miss. Define

$$
I(B)=\int |v_B-u|\,d\mu,\qquad
F(B)=\frac{3}{32\pi}\int |v_B-u|^2\,d\mu.
$$

These quantities and all diameters scale linearly under dilations. Write $d(B)$ for the largest diameter of a connected component of $B$. For positive integers $n$, put

$$
k(n)=\lceil\log_2 n\rceil,\qquad
h(n)=2^{-19-26k(n)-2k(n)^2}.
$$

**Theorem.** Every such $B$ with $n$ components satisfies

$$
I(B)\ \ge\ \pi h(n)\,d(B). \tag{1}
$$

In particular, every admissible body $D$ of area $\pi$ with at most $m$ components satisfies

$$
\boxed{\displaystyle F(D)\ \ge\ \frac{3h(m)^2}{32m^{3/2}}.} \tag{2}
$$

Thus the number of components must tend to infinity along any sequence of bodies of area $\pi$ with visibility tending to zero. Quantitatively, for sufficiently small $F(D)$ the count is at least $\exp(c\sqrt{\log(1/F(D))})$ for an absolute $c>0$.

The proof first obtains a local estimate from a connected obstacle of diameter one. We then bound the interaction between two well-separated subcollections by measuring the **first flight from one subcollection to the other** in the full billiard. This permits a split along a longest edge of a minimum spanning tree, even when the two convex hulls overlap. In the recurrence for the lower bound, the loss depends on the size of the smaller subcollection.

## 1. Scattering and path length

We use the exterior billiard convention of [Plakhov and Roshchina, §1.2, p. 3 and footnote 2](https://arxiv.org/pdf/2401.08928v2#page=3) and their [phase-volume inequality (7), p. 9](https://arxiv.org/pdf/2401.08928v2#page=9). In particular, almost every incident ray escapes after finitely many regular reflections, and the scattering map preserves flux. The same facts apply to any nonempty union of whole components. Indeed, finitely many disjoint compact components have positive pairwise distances, so near each retained component the local boundary is unchanged.

On a smooth transverse section, with arclength $d\sigma$, normal $\nu$ and velocity $w$ of angle $\alpha$, the measure is $|w\cdot\nu|\,d\sigma\,d\alpha$. Orthogonal projection onto $w^\perp$ gives $db\,d\alpha$ on oriented lines, on any branch with a unique intersection. In an arclength chart $\gamma(\sigma)$ the absolute derivative of $\gamma(\sigma)\cdot w^\perp$ in $\sigma$ is $|\nu\cdot w|$. Free flight preserves this measure. At fixed impact point the specular reflection preserves angular length and the absolute value of the normal velocity, so integration first in the angle shows that it preserves this measure. These assertions apply on successive regular branches, including branches stopped on an intermediate transverse section. Partition by the number of preceding collisions and take a disjoint measurable refinement of the countably many local charts.

We omit singular trajectories and tangencies throughout. For a fixed direction, the offsets of tangent lines to a smooth boundary arc are critical values of its scalar projection onto the transverse axis, a null set by the one-dimensional Sard theorem. Integrating over directions and pulling back through finitely many regular flights and reflections again gives a null set. Taking a countable union over collision numbers proves the assertion about tangencies. There are only finitely many subcollections for each fixed body, so all comparisons below can use a common full-measure set.

Let $B_r$ denote the closed disk of radius $r$ about the origin. Suppose $B\subset B_{R/2}$. For lines with $|b|<R$, let $x,y$ be the entry and exit points on $\partial B_R$, let $\ell$ be the length travelled in $B_R$, and abbreviate $v=v_B$. The excess

$$
\delta=\ell-u\cdot(y-x)
$$

is nonnegative and additive over subpaths when the original $u$ is held fixed. A straight flight of length $s$ and direction $w$ contributes $s(1-u\cdot w)$. We have

$$
\int_{|b|<R}\delta\,d\mu\ \le\ R I(B). \tag{3}
$$

Indeed, the outgoing flux in $(y,v)$ is the same as for the empty disk. In the empty disk, the longitudinal displacement is the chord length. Integration over the offsets and directions therefore gives

$$
\int_{|b|<R}(v\cdot y-u\cdot x)\,d\mu=2\pi |B_R|.
$$

The Santaló–Stoyanov phase-volume inequality in the form of Plakhov and Roshchina gives

$$
\int_{|b|<R}\ell\,d\mu\le 2\pi |B_R\setminus B|.
$$

Equivalently, initial line data and elapsed time before exit map injectively almost everywhere into free position and velocity. Backward motion recovers the entry, and the preserved volume element is $db\,d\theta\,dt$. Inaccessible phase points allow a strict inequality. Subtracting gives $\int\delta\,d\mu\le \int(v-u)\cdot y\,d\mu-2\pi |B|$, which implies (3).

## 2. A local estimate from a component of diameter one

Normalize $d(B)=1$. Choose a component $K$ with diameter endpoints $\pm e/2$ after a translation, where $|e|=1$. Every point of $K$ lies within distance one of both endpoints, hence $K\subset B_{\sqrt{3}/2}$. Suppose $B\subset B_{R/2}$ and $R\ge4$. We claim

$$
I(B)\ \ge\ \frac{\pi}{2^{17}nR}. \tag{4}
$$

Consider the lines with $|u^\perp\cdot e|\ge3/4$ and $|b|\le1/8$. Their angular range has length at least $2\pi/3$, so their measure is at least $\pi/6$. In coordinates $s(p)=u\cdot p$ and $q(p)=u^\perp\cdot p-b$, the two endpoints of $K$ satisfy $q\ge1/4$ and $q\le-1/4$ in some order. Connectedness of the projection of $K$ implies that each line meets $K$.

Choose one point $z$ in each component. Discard lines intersecting any component whose chosen point has $|z|>100n$. For such a line $|u^\perp\cdot z|\le9/8$, so the angular range excluded per component has length at most $4\arcsin(9/(800n))\le 2\pi\cdot9/(800n)$. Multiplying by the offset range $1/4$ and summing excludes measure at most $9\pi/1600$. At least $\pi/8$ remains. On each remaining regular ray the first impact $p_0$ satisfies $|p_0|\le100n+1$. It occurs no later than the first point of $K$ on the initial line.

Follow the ray from $x$ until it reaches $s=2$ or exits the disk, whichever comes first.

* If it attains $|q|=1/8$ on this part of the path, let $p$ be the first such point. The displacement from $p_0$ to $p$ has longitudinal coordinate at most $100n+3$. Using the straight distance as a lower bound on length and the monotonic decrease of $t\mapsto\sqrt{t^2+1/64}-t$, we obtain

  $$
  \delta\ \ge\ \sqrt{(100n+3)^2+1/64}-(100n+3)
       \ \ge\ \frac1{2^{14}n}.
  $$

  For the second inequality, rationalize and use $\sqrt{(100n+3)^2+1/64}+(100n+3)\le207n<256n$.

* It cannot reach $s=2$ while remaining in $|q|<1/8$. Otherwise there is a path in this strip from $s(x)<-2$ to $s=2$. At each of its finitely many contacts with $K$, the two adjacent legs lie on the same free side of a regular smooth boundary arc. Choose disjoint short time intervals around these contacts and, in a local boundary chart at each one, join the two nearby points by a detour on that side. The detours can be kept inside the open strip. The resulting path misses $K$.

  From the right endpoint descend to $q=-3$, travel along that line to $s=s(x)$, and ascend to $x$. These three segments miss $K\subset B_1$. The resulting closed curve has different winding numbers about the two diameter endpoints of $K$. Indeed, homotope the top path linearly to its chord inside the strip, keeping its endpoints and the three closing segments fixed. Neither diameter endpoint is crossed. The resulting simple quadrilateral contains just the lower diameter endpoint. But the original closed curve is disjoint from $K$, and its winding number is locally constant on its complement, hence constant on the connected set $K$. This is a contradiction.

* If the ray exits inside the strip before reaching $s=2$, then $|u^\perp\cdot y|\le1/4$ and $s(y)<0$ because $R\ge4$. Consequently $s(y)-s(x)\le R-\sqrt{R^2-1/16}<1$. Reaching the first impact inside $B_{R/2}$ costs at least $R/2$ of length, so $\delta\ge1$.

Thus $\int\delta\,d\mu\ge\pi/(2^{17}n)$. Equation (3) gives (4).

## 3. Interaction between two subcollections

Continue to assume $d(B)=1$. Partition the components into two nonempty groups with unions $A,C$, component counts $a,b_*$, and maximal component diameters $d_A,d_C$, respectively. Set $\rho=\operatorname{dist}(A,C)$. If $\rho\ge4$, then

$$
I(B)\ \ge\ I(A)+I(C)-\frac{32\pi a b_* d_A d_C}{\rho}. \tag{5}
$$

To prove this, let $E_{ij}$ be the set of oriented straight lines meeting component $K_i$ of $A$ and component $K_j$ of $C$. Write $d_i,d_j$ for their diameters and choose representatives $z_i\in K_i$, $z_j\in K_j$. Such a line satisfies

$$
|u^\perp\cdot(z_i-z_j)|\le d_i+d_j.
$$

Its angular range has length at most $4\arcsin((d_i+d_j)/\rho)\le2\pi(d_i+d_j)/\rho$, and for each direction the common offsets have length at most $\min(d_i,d_j)$. Thus

$$
\mu(E_{ij})\le\frac{4\pi d_i d_j}{\rho},\qquad
S:=\sum_{i,j}\mu(E_{ij})\le\frac{4\pi a b_* d_A d_C}{\rho}.
$$

Write $E=\bigcup_{i,j}E_{ij}$. Let $J$ be the incoming lines whose **full-body trajectory** has impacts in both groups. We claim $\mu(J)\le 2S$.

For a ray in $J$, mark its first free flight whose two consecutive impacts are in different groups. Fix an ordered pair $i\to j$ for these impacts. The perpendicular bisector of the segment $[z_i,z_j]$ strictly separates the two components, since $\rho\ge4$ and each has diameter at most one. The marked free flight crosses this bisector transversely at a unique point. Record that point and the velocity there.

From this record follow the full billiard backwards to its first exit from a circle containing the entire body in its interior. This recovers the incident ray uniquely, even if the trajectory had previously crossed the same section. Only a short open piece of the bisector in the free region around the crossing is needed, even if another part intersects an obstacle. The measure on crossing records is the transverse flux by §1, applied on the branches with the specified collision history up to the crossing. The images of disjoint branches are disjoint by backward uniqueness. Passing from the recorded point and velocity to the oriented supporting line preserves this measure and is injective, since the bisector is transverse to the flight. Every such supporting line belongs to $E_{ij}$. Thus the incident measure for this ordered pair is at most $\mu(E_{ij})$. Summing over pairs and both orders proves the claim, with no factor for the number of reflections.

On $E$, at most $4$ per ray is lost from the sum of the two isolated integrands when the full integrand is used. Outside $E$, at most one isolated integrand is nonzero, so the loss is at most $2$. Moreover outside $E\cup J$ the full integrand equals the sum of the two isolated ones. Indeed, the initial straight line hits at most one group, and a full trajectory visiting just that group is also its isolated trajectory. Therefore

$$
I(A)+I(C)-I(B)\le4\mu(E)+2\mu(J)\le8S,
$$

which proves (5). No separation of the convex hulls of $A$ and $C$ was used.

## 4. Induction on the component count

We prove (1) by strong induction. If $d(B)=0$, the inequality is immediate. Otherwise scale to $d(B)=1$ and center $K$ as in §2. When $n=1$, equation (4) with $R=4$ gives (1).

For $n\ge2$, form a complete graph on the components, weighting each edge by the minimum Euclidean distance between its two components. Choose a minimum spanning tree and delete an edge of largest weight $\rho$. Let $A,C$ be the two resulting groups, named so that $a\le b_*$, $a+b_*=n$. No edge across this cut has weight smaller than $\rho$, since it would give a cheaper spanning tree by replacement. Therefore $\operatorname{dist}(A,C)=\rho$. Every edge of the original tree has weight at most $\rho$.

Put $k=k(n)$. Since $a\le n/2$ and $h$ is nonincreasing,

$$
h(a)\ge 2^{24+4k} h(n)\ge 2^{24} n^4 h(n),\qquad h(b_*)\ge h(n). \tag{6}
$$

There are two cases.

**Large gap.** If $\rho\ge32n^2/h(a)$, then $\rho\ge4$. By (5), the induction hypothesis, $a b_*\le n^2/4$, and $d_C\le1$,

$$
\begin{aligned}
I(B)&\ge \pi h(a)d_A+\pi h(b_*)d_C
       -\frac{32\pi a b_* d_A d_C}{\rho}\\
&\ge \pi\big(\tfrac34 h(a)d_A+h(b_*)d_C\big)
 \ \ge\ \pi h(n).
\end{aligned}
$$

The last step uses (6) and $\max(d_A,d_C)=1$. This covers either location of a component of diameter one.

**Small gap.** If $\rho<32n^2/h(a)$, then every point of $B$ is within distance $1+(n-1)(\rho+1)$ of the origin. To see this, follow the tree path from $K$ to the component containing the point. Each tree edge costs at most $\rho$ between nearest points, and traversing one component costs at most one in Euclidean distance. Thus $B\subset B_{R/2}$ for $R=4n\max(1,\rho)$. Applying (4) and (6),

$$
I(B)\ \ge\ \frac{\pi}{2^{19}n^2\max(1,\rho)}
       \ \ge\ \frac{\pi h(a)}{2^{24}n^4}
       \ \ge\ \pi h(n).
$$

This proves (1) after scaling back.

## 5. From the first moment to visibility

Let $D$ have area $\pi$, $n\le m$ components and $\lambda=d(D)$. The planar isodiametric inequality gives $\pi\le m\pi\lambda^2/4$, so $\lambda\ge 2/\sqrt m$. Indeed, the difference set $K_i-K_i$ lies in a disk of radius $\lambda$ and has area at least $4|K_i|$ by Brunn–Minkowski.

The lines meeting $D$ have measure at most $2\pi m\lambda$, since each component has projected width at most $\lambda$ in every direction. Cauchy–Schwarz and (1) give

$$
F(D)\ \ge\ \frac{3 I(D)^2}{64\pi^2 m\lambda}
      \ \ge\ \frac{3h(m)^2\lambda}{64m}
      \ \ge\ \frac{3h(m)^2}{32m^{3/2}},
$$

as claimed.

One explicit form of the inverse estimate uses the actual count $n$. For $F(D)<2^{-42}$ we must have $n\ge2$ by (2) with $m=1$ in the connected case. Put $t=\log_2 n\ge1$. Taking $m=n$ in (2) and using $k(n)\le t+1$ gives

$$
\log_2(1/F(D)) \le \log_2(32/3)+38+52(t+1)+4(t+1)^2+\tfrac32 t
\le 164 t^2.
$$

Thus $n\ge 2^{\sqrt{\log_2(1/F(D))/164}}$ in that regime. The constant is only intended to make the dependence explicit.

## Context and provenance

The model, the flux law and the phase-volume estimate are from [A. Plakhov and V. Roshchina, *The problem of optimal camouflaging*, §§1.2 and 2.1](https://arxiv.org/pdf/2401.08928v2). Their [Remark 3](https://arxiv.org/pdf/2401.08928v2#page=8) asks about visibility without a common bounding ball. [R. Karasev, A. Petrunin and A. Plakhov, *An isoperimetric inequality for mean shadow*, pp. 2–3](https://arxiv.org/pdf/2606.10608v2#page=3) distinguish elastic scattering from mean shadow. Their [planar discussion in §5, pp. 9–10](https://arxiv.org/pdf/2606.10608v2#page=9) separates clusters for a projection problem. In the elastic setting, a reflected ray can travel between groups even when its initial line misses one of them. Section 3 accounts for these paths.
