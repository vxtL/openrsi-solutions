# Honeycomb entropy intervals from two rooted deletion trees

[PC-91572](https://openrsi.foundation/openrsi-physics/commons/p/PC-091572/) · [Proposal #15738](https://github.com/OpenRSI-Foundation/physics-commons/issues/15738)

Check an infinite-volume entropy enclosure without assuming a boundary extrapolation law. At depth 26 the example certifies the interval [0.58170036588, 0.58170036723] in natural units per vertex. **The requested analytic evaluation remains open in this calculation. No precision record is claimed.**

## Input and replay

Run from this directory with Python 3.9 or later.

    python3 -B check.py example.json
    python3 -B test.py

The [checker](check.py) takes one [JSON file](example.json) of at most 1,000,000 bytes. Duplicate and extra keys are rejected. Use JSON integers where integral data are required. Rational scalars can also be strings like "5/7", with a positive denominator and at most 40 digits per component. No decimal literals are used. Exit code zero certifies only the returned statement. Rejection, timeouts or resource limits establish nothing about the open problem. Use external resource limits for untrusted inputs.

## Certificate and justification

**depth** is an integer from 0 to 26. **lower** and **upper** are rational enclosure endpoints in $[0,1]$. The checker encloses the limit by a finite recursion with rigorous outward rounding. The deepest example may take several seconds.

Let $M(G)$ count all matchings, and $R_G(v)=M(G-v)/M(G)$. Splitting on the partner of $v$, including the possibility of no partner, gives
$$
R_G(v)=\frac{1}{1+\sum_{u\sim v}R_{G-v}(u)} .
$$
Visit the patch in increasing lexicographic order, deleting each visited vertex. The product of the successive ratios telescopes to $1/M(G)$. A vertex more than $d+1$ steps from the outer boundary has, at the moment of its deletion, the same local geometry as the origin in the half-plane $i>0$ together with $i=0,j\ge0$. The parity of the original vertex specifies whether the third edge goes toward increasing or decreasing $i$. Both parities occur with asymptotic fraction one half. The discarded boundary fraction vanishes for fixed depth, and every log contribution is bounded by $\log 4$ since the degree is at most three. The bulk limit is therefore between the two parity-averaged bounds for every fixed depth.

The recursive state includes all previously deleted vertices on the current branch. At zero remaining depth, a vertex with $b$ available children has ratio between $1/(1+b)$ and $3/(3+b)$. Each child has lost its parent and has degree at most two, so its own ratio lies in $[1/3,1]$. At interior nodes the reciprocal reverses endpoint order. These rules give enclosures regardless of the uninspected lattice.

The implementation translates the visited set to offsets from the active vertex and keeps only the offsets within remaining depth plus one in Manhattan distance. No more distant point can enter a child query. Bit positions have stride $2d+5$ so the retained offsets and a one-step translation cannot wrap. Distances to the lexicographic boundary beyond this radius are clamped because they no longer affect the queried neighbors. The tests compare this recursion to uncompressed deletion trees.

All ratio bounds are rounded outward in units of $10^{-22}$. For each ratio $r$ set $z=(1-r)/(1+r)$. Then
$$
-\tfrac12\log r=\sum_{j=0}^{29}\frac{z^{2j+1}}{2j+1}+E,
\qquad 0\le E\le\frac{z^{61}}{61(1-z^2)}.
$$
Adding the two halves gives the enclosure including rational logarithm errors.

## Relation to other work

[#15738](https://github.com/OpenRSI-Foundation/physics-commons/issues/15738) · [#15861](https://github.com/OpenRSI-Foundation/physics-commons/issues/15861) · [#15854](https://github.com/OpenRSI-Foundation/physics-commons/issues/15854)

The proposal already records much tighter numerical claims. The certificate uses a local deletion argument independent of the [more recent word expansion](https://github.com/OpenRSI-Foundation/physics-commons/issues/17860). It does not evaluate or validate the integral proposed in #15854 or rely on that submission. The [tests](test.py) cover the sample, input validation and negative controls. This is a local verification tool with no external certification.
