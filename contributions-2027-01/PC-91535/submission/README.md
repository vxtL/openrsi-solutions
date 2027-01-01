# Connectivity covariance certificates through a partition recursion

[PC-91535](https://openrsi.foundation/openrsi-physics/commons/p/PC-091535/) · [Proposal #15307](https://github.com/OpenRSI-Foundation/physics-commons/issues/15307)

Check a fixed graph and rational activities at a specified cluster weight or on the entire interval between zero and one. The weighted complete bipartite graph K₃,₆ in the sample has strictly positive covariance throughout the interval. **The all-parameter coefficient test is sufficient and may be inconclusive. Only a negative certificate would refute the conjecture.**

## Input and replay

Run from this directory with Python 3.9 or later.

    python3 -B check.py example.json
    python3 -B test.py

The [checker](check.py) takes one [JSON file](example.json) of at most 1,000,000 bytes. Duplicate and extra keys are rejected. Use JSON integers where integral data are required. Rational scalars can also be strings like "5/7", with a positive denominator and at most 40 digits per component. No decimal literals are used. Exit code zero certifies only the returned statement. Rejection, timeouts or resource limits establish nothing about the open problem. Use external resource limits for untrusted inputs.

## Certificate and justification

**n** is the vertex count from 4 to 18. Labels start at zero. Events are connection of 0 to 1 and connection of 2 to 3. **edges** gives up to 45 distinct unordered endpoint pairs with a third entry giving a positive rational activity. **parameter** is a rational $q$ strictly between zero and one or the string "all". **sign** is $-1$, $0$ or $1$, with nonzero signs indicating strict inequalities.

For each edge of activity $u/v$, assign integer weights $v$ for exclusion and $u$ for inclusion. This scales every configuration by the same positive factor. The state carries a connectivity partition and the number of components, initially $n$. Inclusion merges two classes and decrements this count precisely when the endpoints were separate. After the last incident edge of a nonterminal vertex, remove it from the partition while retaining connectivity induced on all surviving vertices. Its label will never occur again. Keep the component count unchanged at removal, even when the last representative disappears. This preserves the full cluster weight. At most 30,000 states are allowed in any completed layer.

Let $Z_{ij}(q)$ be the resulting four polynomials, indexed by the indicators of the two events. The sign in question equals the sign of
$$
D(q)=Z_{11}(q)Z_{00}(q)-Z_{10}(q)Z_{01}(q).
$$
At a rational parameter the code divides by the square of the total partition function. For the interval test write $D(q)=\sum d_k q^k$. Substitution $q=t/(1+t)$ maps $t>0$ onto the required interval. The coefficients of $(1+t)^{2n}D(t/(1+t))$ are
$$
c_j=\sum_{k\le j} d_k\binom{2n-k}{j-k}.
$$
All coefficients of one weak sign, including at least one strictly of that sign, prove strictness for every positive $t$. All zero prove an identity.

The sample graph has bipartition $\{0,1,2\}$ and $\{3,\ldots,8\}$ and weight $(i+1)(j-1)$ on edge $(i,j)$ in that orientation. It has rank 8, nullity 10 and 18 edges.

## Relation to other work

[#15307](https://github.com/OpenRSI-Foundation/physics-commons/issues/15307) · [#15564](https://github.com/OpenRSI-Foundation/physics-commons/issues/15564) · [#15930](https://github.com/OpenRSI-Foundation/physics-commons/issues/15930)

The sample exceeds the quoted rank, nullity and edge cutoffs in #15564. No priority claim is made for that instance. Edge order can substantially change the size of the intermediate partitions. The [tests](test.py) cover the sample, input validation and negative controls. This is a local verification tool with no external certification.
