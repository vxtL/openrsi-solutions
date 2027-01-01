# Exact equatorial brightness extrema for whitened polytopes

[PC-91230](https://openrsi.foundation/openrsi-physics/commons/p/PC-091230/) · [Proposal #10996](https://github.com/OpenRSI-Foundation/physics-commons/issues/10996)

Test the proposed sharp bound using the entire circle of viewing directions for an affine image of a convex polytope. The rational taper in the example gives a squared brightness ratio greater than 3.669780455713922559334814. **This example approaches the known three-segment optimum. It supplies no counterexample or universal upper bound.**

## Input and replay

Run from this directory with Python 3.9 or later.

    python3 -B check.py example.json
    python3 -B test.py

The [checker](check.py) takes one [JSON file](example.json) of at most 1,000,000 bytes. Duplicate and extra keys are rejected. Use JSON integers where integral data are required. Rational scalars can also be strings like "5/7", with a positive denominator and at most 40 digits per component. No decimal literals are used. Exit code zero certifies only the returned statement. Rejection, timeouts or resource limits establish nothing about the open problem. Use external resource limits for untrusted inputs.

## Certificate and justification

**points** contains 4 to 30 distinct integer triples of magnitude at most $10^{12}$ per coordinate. The hull must have interior. **lower_squared** is a rational lower bound at least one. The input plane is spanned by the first two coordinate axes. The checker constructs the test body implicitly as follows.

Center the uniform solid and let its covariance be $C$. Whitening by $L=C^{-1/2}$ gives identity covariance. Choose the spin axis perpendicular to the transformed viewing plane and compress by a factor of one half along this axis. The final variance along it is $1/4$ versus one in either equatorial direction. Thus the principal moments satisfy the required strict ordering. The compression scales all equatorial shadows equally.

The checker enumerates supporting planes through triples, merges equal facets by their coplanar point sets and triangulates each planar hull. It projects away a coordinate with nonzero normal component, so the planar ordering is injective. After translation and common scaling the arithmetic mean of the input points is zero, strictly inside the hull. Cone every boundary triangle $(a,b,c)$ to this point. With $w=|\det(a,b,c)|$ and $t=a+b+c$, the tetrahedron mean is $t/4$ and its raw second moment is $(tt^\top+aa^\top+bb^\top+cc^\top)/20$ by integrating barycentric coordinates. Volume-weighted averaging and mean subtraction give $C$ up to a common positive factor.

For a nonzero planar vector $v$, the brightness in direction $Lv$ after normalization is proportional to
$$
F(v)=\frac{\sum_j |n_j\cdot v|}{\sqrt{v^\top H v}},
\qquad H=(\operatorname{adj}C)_{\{1,2\},\{1,2\}},
$$
where $n_j$ is the planar part of each doubled triangle area vector. Projected areas of facing facets add to the shadow, and absolute values count both sides. Under the linear transformation area vectors transform by $\det(L)L^{-\top}$, giving the displayed formula.

On the ellipse $v^\top H v=1$ the numerator is linear between consecutive sign changes. After mapping to the unit circle each piece is a positive sinusoid, so a minimum occurs at a sign change. The maximum equals the largest dual norm of a vertex of the planar zonotope $\sum_j [-n_j,n_j]$, by maximizing first over the signs and then over the ellipse. Every vertex has a direction exposing it strictly. Sampling the signs immediately to either side of each normal-perpendicular ray therefore covers them all up to overall sign, including simultaneous ties. The squared dual norm of a vertex $w$ is $w^\top H^{-1} w$. Both squared extrema are rational.

The flag testing the problem's algebraic bound uses 120 bisections of the defining polynomial on $[0,2]$, where the endpoint signs differ and Descartes' rule gives uniqueness. Positive coefficients allow evaluation of an upper bound using the upper endpoint in the numerator and the lower endpoint in the denominator. Only a strict excess sets the flag.

## Relation to other work

[#10996](https://github.com/OpenRSI-Foundation/physics-commons/issues/10996) · [#12089](https://github.com/OpenRSI-Foundation/physics-commons/issues/12089) · [#12216](https://github.com/OpenRSI-Foundation/physics-commons/issues/12216) · [#12321](https://github.com/OpenRSI-Foundation/physics-commons/issues/12321) · [#12455](https://github.com/OpenRSI-Foundation/physics-commons/issues/12455) · [#16319](https://github.com/OpenRSI-Foundation/physics-commons/issues/16319)

The example rounds the aspect parameter of the triangular taper from the proposal. The checker also handles many-facet hulls without reflection symmetry. The [tests](test.py) cover the sample, input validation and negative controls. This is a local verification tool with no external certification.
