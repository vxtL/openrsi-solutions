# Disjoint contraction boxes for three softened gravitating centers

[PC-91484](https://openrsi.foundation/openrsi-physics/commons/p/PC-091484/) · [Proposal #14386](https://github.com/OpenRSI-Foundation/physics-commons/issues/14386)

Certify a lower bound on the number of distinct force zeros for one noncollinear system. The example has seven disjoint certified boxes for unequal masses, a scalene triangle and common radius 0.7. **No upper count follows outside the supplied boxes. Eight such boxes would refute the proposed bound.**

## Input and replay

Run from this directory with Python 3.9 or later.

    python3 -B check.py example.json
    python3 -B test.py

The [checker](check.py) takes one [JSON file](example.json) of at most 1,000,000 bytes. Duplicate and extra keys are rejected. Use JSON integers where integral data are required. Rational scalars can also be strings like "5/7", with a positive denominator and at most 40 digits per component. No decimal literals are used. Exit code zero certifies only the returned statement. Rejection, timeouts or resource limits establish nothing about the open problem. Use external resource limits for untrusted inputs.

## Certificate and justification

Inputs are rational. **centers** gives three noncollinear planar pairs, **masses** three positive values, **h** the common positive core radius and **radius** the positive half-width $r$ used for every box. **boxes** lists 1 to 64 candidate centers. Closed squares must be pairwise disjoint. Newton iteration suggested the sample centers. The verifier uses exact arithmetic on their rounded values.

Every planar zero is also a spatial zero. For a source at $a$ define $d=a-x$, $t=h^2+\|d\|^2$ and $w=m t^{-3/2}$. Its contributions to the force $F$ and Jacobian $J$ are $w d$ and $w(3dd^\top/t-I)$. At the candidate center $p$ replace $w$ by $\lfloor 10^{32}w\rfloor/10^{32}$ using integer square root. This gives approximate values $F_0,J_0$ with force error at most $10^{-32}\sum\|a-p\|_\infty$ and entrywise Jacobian error at most $12\cdot10^{-32}$, summing all three sources.

Differentiating a Jacobian entry gives three terms bounded by $3m/t^2$ each and one bounded by $15m/t^2$. Thus every entry throughout the square differs from $J_0$ by at most
$$
E=12\cdot10^{-32}+48r\sum_i m_i/h^4 .
$$
Reject a singular $J_0$. Put $R=J_0^{-1}$. In the induced infinity norm the map $x\mapsto x-RF(x)$ has Lipschitz constant at most $2E\|R\|_\infty$ on the square. The verifier bounds the center shift by $\|RF_0\|_\infty$ plus the force error times $\|R\|_\infty$. The sum of that bound and the Lipschitz bound times $r$ must be strictly below $r$. This gives a contraction into the same square. Its unique fixed point solves the original equation because $R$ is invertible.

## Relation to other work

[#14386](https://github.com/OpenRSI-Foundation/physics-commons/issues/14386) · [#15359](https://github.com/OpenRSI-Foundation/physics-commons/issues/15359) · [#15440](https://github.com/OpenRSI-Foundation/physics-commons/issues/15440) · [#15640](https://github.com/OpenRSI-Foundation/physics-commons/issues/15640)

The sample lies above the small-radius range in #15359 and #15440. A subsequent [submission](https://github.com/OpenRSI-Foundation/physics-commons/issues/17679) reports a general upper bound of seven. This instance checker neither uses nor verifies its proof. The certificate checks the existence and separation of individual zeros only. The [tests](test.py) cover the sample, input validation and negative controls. This is a local verification tool with no external certification.
