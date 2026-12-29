# Why the certificates work

For fixed admissible parameters in the input intervals, put $d_i=q-a_i$ and $r_i=|d_i|$. The gradient and Hessian of the [stated potential](https://github.com/OpenRSI-Foundation/physics-commons/issues/10275) are

$$
 g(q)=q-\sum_i m_i d_i/r_i^3,\qquad
 H(q)=I+\sum_i m_i(3d_id_i^t/r_i^5-I/r_i^3).
$$

In particular $\mathrm{tr}\,H=2+\sum_i m_i/r_i^3>0$. Thus a positive determinant gives a minimum and a negative one gives a saddle at a zero.

## Arithmetic and isolation

[verify.py](verify.py) stores interval endpoints as integers divided by $S=2^{128}$. Fractions are parsed exactly. Interval products use directed rounding of the four endpoint products. Reciprocals require a strictly positive lower endpoint. For a nonnegative scaled interval $[l,h]/S$, square roots use $[\lfloor\sqrt{Sl}\rfloor,\lfloor\sqrt{Sh}\rfloor+1]/S$. Squaring uses minimum and maximum absolute values, including zero when appropriate. Each enclosure follows by monotonicity and interval inclusion. The large integer operations have no fixed word length.

For a submitted rectangle, let $B$ be its outward rounding, $B'$ its inward rounding, $p$ the grid midpoint rounded down and $R_j$ the greatest distance from $p_j$ to an endpoint of $B_j$. The program verifies disjointness on the larger boxes. It computes interval bounds $G$ for $g(p)$ and $J$ for $H(B)$ over the entire parameter family. It requires a strict determinant sign throughout. A constant matrix $C$ is made by rounding an inverse of the midpoint Hessian. Its determinant is checked separately.

Let $|X|_*$ denote the larger absolute endpoint of an interval. In row $i$ require

$$
 |(CG)_i|_*+\sum_j |(I-CJ)_{ij}|_* R_j
 < \min(p_i-\inf B'_i,\sup B'_i-p_i).
$$

The integral form of the mean value theorem sends all of $B$ into $B'$ under $q\mapsto q-Cg(q)$. The row inequalities also give a strict contraction in the maximum norm weighted by $R_j$, since the right side is at most $R_i$. The fixed point is unique on $B$ and lies inside the submitted box. Invertibility of $C$ makes it a zero of $g$. This reasoning holds separately for every allowed parameter vector using the same enclosures.

## Whole-plane exclusion

Take $A$ bounding all site norms by the maximum position one-norm and $M$ bounding total mass. Choose a power of two $L>A$ with $L(L-A)^2>M$. For $|q|\ge L$ the gravitational force has norm at most $M/(L-A)^2<L$, which precludes equilibrium. Subdivide $[-L,L]^2$ into closed quarters. A leaf is discharged in any of the following cases.

1. The interval gradient excludes zero in at least one coordinate.
2. With cell midpoint $p$, component radii $R_j$ and Hessian enclosure $J$, a row $v$ of the adjugate of the midpoint Hessian satisfies
   $$
   \operatorname{dist}(0,vG)>\sum_j |(vJ)_j|_*R_j.
   $$
   Integrating the derivative on the segment from $p$ excludes a zero anywhere in that cell. This test needs no matrix inverse.
3. Near a possible pole $i$, a lower bound for $m_i/r_i^2$ strictly exceeds the sum of an upper bound for $|q|$ and upper bounds for all the other $m_j/r_j^2$. The triangle inequality excludes zeros off the pole. The pole itself lies outside the domain.
4. The entire cell lies in a previously isolated outer rectangle.

The first two tests require strictly positive lower distance bounds. A complete run must cover the entire square. A remaining unresolved cell, depth limit or work limit prevents a complete verdict. Overlaps of cell boundaries are harmless because counting uses the pairwise disjoint isolation boxes. Thus even possible unlisted degenerate equilibria have been excluded when complete mode succeeds.

## Why partial lists suffice for disproof

For a nondegenerate configuration with $P$ minima and $T$ saddles, the outer winding of $g$ is $+1$ by the large-radius estimate. Each sufficiently small positively oriented circle about a site contributes $+1$ since the field is asymptotic to the negative radial field. Subtracting those inner windings gives $P-T=1-n$. This is the index reduction in the [proposal](https://github.com/OpenRSI-Foundation/physics-commons/issues/10275).

Even if the untested equilibria are singular, translate all centers by a common arbitrarily small vector $h$. At position $q+h$ the new field equals $g(q)+h$. Sard's theorem on the punctured plane supplies arbitrarily small regular values $-h$. All original certified roots persist by the implicit function theorem. At the translated parameters the roots are isolated in a compact set away from all sites, hence finite. The generic maximum in the question allows these translated parameters. Consequently a partial list of $p$ minima and $s$ saddles implies

$$
 N(n)\ge\max(2p+n-1,2s-n+1).
$$

This proves the one-sided decision rule. For a partial input, the lower bound concerns the optimization over parameters. Only the roots individually certified in boxes are guaranteed at every original parameter.
