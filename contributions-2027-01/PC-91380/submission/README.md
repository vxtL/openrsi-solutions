# Average mixing rank from a pair of integer commutator ranks

[PC-91380](https://openrsi.foundation/openrsi-physics/commons/p/PC-091380/) · [Proposal #13552](https://github.com/OpenRSI-Foundation/physics-commons/issues/13552)

Test a finite graph for average mixing rank two, including repeated adjacency eigenvalues. The example certifies rank eight for a path of order fifteen. Its two auxiliary ranks are 105 and 98. **Only a connected simple graph of odd order greater than three and rank two would answer the existence question.**

## Input and replay

Run from this directory with Python 3.9 or later.

    python3 -B check.py example.json
    python3 -B test.py

The [checker](check.py) takes one [JSON file](example.json) of at most 1,000,000 bytes. Duplicate and extra keys are rejected. Use JSON integers where integral data are required. Rational scalars can also be strings like "5/7", with a positive denominator and at most 40 digits per component. No decimal literals are used. Exit code zero certifies only the returned statement. Rejection, timeouts or resource limits establish nothing about the open problem. Use external resource limits for untrusted inputs.

## Certificate and justification

**order** is an integer from 3 to 31. **edges** lists distinct unordered pairs using zero-based indices. The graph must be connected and loopless. **rank** is the proposed exact rank. Even orders and order three serve as controls.

Let $A$ be the adjacency matrix and $P_\lambda$ its real orthogonal spectral projectors. On the real symmetric matrices with Frobenius inner product, the orthogonal projection onto the commutant is
$$
\mathcal P(X)=\sum_{\lambda}P_\lambda X P_\lambda .
$$
Distinct frequencies average to zero, so the time-averaged matrix has entries $M_{ij}=\sum_\lambda(P_\lambda)_{ij}^2$. With $D$ the diagonal embedding, this is $D^*\mathcal P D=(\mathcal P D)^*(\mathcal P D)$. Its nullity is the dimension of the diagonal matrices orthogonal to every commuting symmetric matrix.

On skew-symmetric matrices define $T(B)=AB-BA$. The output is symmetric. Cyclicity of trace shows that the orthogonal complement of its image is exactly the symmetric commutant, since $AX-XA$ is skew for symmetric $X$. The dimension of the diagonal subspace in the image of $T$ is thus the rank drop when diagonal entries are removed from its output. Consequently
$$
\operatorname{rank}M=n-\operatorname{rank}T+\operatorname{rank}(\mathrm{offdiag}\circ T).
$$
The code forms the columns for the basis $E_{ij}-E_{ji}$, retaining only one copy of each symmetric entry. Sparse elimination uses integer cross multiplication and divides only by common factors of the entire current column.

## Relation to other work

[#13552](https://github.com/OpenRSI-Foundation/physics-commons/issues/13552) · [#14586](https://github.com/OpenRSI-Foundation/physics-commons/issues/14586) · [#15467](https://github.com/OpenRSI-Foundation/physics-commons/issues/15467) · [#16235](https://github.com/OpenRSI-Foundation/physics-commons/issues/16235)

Companion results give strong necessary restrictions on a putative example. This calculation works directly with adjacency data and needs neither numerical eigenvectors nor a simplicity hypothesis. The [tests](test.py) cover the sample, input validation and negative controls. This is a local verification tool with no external certification.

## Coverage and comparison

The spectral calculation linked from [#13552](https://github.com/OpenRSI-Foundation/physics-commons/issues/13552) uses a minimal polynomial. This verifier takes an edge list and compares two integer commutator ranks without computing eigenvalues or a minimal polynomial. Compare the [earlier script](https://github.com/Kuprel/oqm-a57/blob/5a651362b16982fcfa99a38a7aa306a22123187f/check.py).

The graph order is capped at 31. The path on 15 vertices is a calibration. In particular [#16774](https://github.com/OpenRSI-Foundation/physics-commons/issues/16774) excludes rank two at orders 15 and 17. The checker can also evaluate irregular graphs on 19 to 31 vertices, subject to runtime.
