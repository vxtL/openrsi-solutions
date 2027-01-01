# Exact circuit masses in the full-density cubic mirror model

[PC-91516](https://openrsi.foundation/openrsi-physics/commons/p/PC-091516/) · [Proposal #15274](https://github.com/OpenRSI-Foundation/physics-commons/issues/15274)

Certify an upper bound on the probability that a specified edge belongs to an infinite trail. Closing circuits through length twelve gives an escape-probability upper bound of 722128387/732421875. **Finite closure counts cannot establish that the infinite-trail probability is positive.**

## Input and replay

Run from this directory with Python 3.9 or later.

    python3 -B check.py example.json
    python3 -B test.py

The [checker](check.py) takes one [JSON file](example.json) of at most 1,000,000 bytes. Duplicate and extra keys are rejected. Use JSON integers where integral data are required. Rational scalars can also be strings like "5/7", with a positive denominator and at most 40 digits per component. No decimal literals are used. Exit code zero certifies only the returned statement. Rejection, timeouts or resource limits establish nothing about the open problem. Use external resource limits for untrusted inputs.

## Certificate and justification

**length** is an even integer from 4 to 14. **upper** is a rational target in $[0,1]$. The traversal has a ten-million-node budget after distance pruning. At the upper end the budget may be exceeded. Failure supplies no certificate.

Start by traversing the edge from the origin in direction $+x$. At a vertex where $j$ matched pairs have already been exposed, the incoming unmatched port has $5-2j$ possible partners. Each choice leaves the same number of perfect matchings on the remaining ports. This law holds conditionally on the complete exploration history by independence at different vertices and deferred decisions on unused ports.

The traversal stores completed pairs through their used port masks. At the origin its initial $+x$ port remains unmatched. Selecting that port closes the trail and brings no new edge. Selecting any other unused port traverses an unused edge, since a previously explored edge has its port already recorded at both ends except at the starting port and the current incoming port. We never continue a closed trail. On every finite prefix, disjoint choices of matched partners therefore produce disjoint events, with unrestricted completions summed implicitly.

At the $n$th pairing choice the weight denominator is taken to be $15^n$. A branch multiplies the numerator by $15/(5-2j)$, always integral. Four transverse choices at the first encounter are equivalent by rotations about the starting edge. At length $n$ the trail can close by the cutoff only if the current Manhattan distance to the origin does not exceed the remaining number of edges. This pruning cannot remove any counted circuit.

The output lists probabilities of closure at each exact length. For example four unit squares contain the starting edge and each requires four first-visit pairings. Their total mass is $4/625$. Subtracting the accumulated closure mass from one leaves all longer circuits together with all infinite trails.

## Relation to other work

[#15274](https://github.com/OpenRSI-Foundation/physics-commons/issues/15274) · [#16092](https://github.com/OpenRSI-Foundation/physics-commons/issues/16092)

The earlier work [#16092](https://github.com/OpenRSI-Foundation/physics-commons/issues/16092) and [#16568](https://github.com/OpenRSI-Foundation/physics-commons/issues/16568) concerns lower bounds on finite-radius escape. Here the calculation goes in the opposite direction by explicitly summing short circuits. No assumption on the long-distance tail enters the bound. The [tests](test.py) cover the sample, input validation and negative controls. This is a local verification tool with no external certification.
