# Exact worst-case acceptance for real interferometers with a uniform input shuffle

[PC-91570](https://openrsi.foundation/openrsi-physics/commons/p/PC-091570/) · [Proposal #15732](https://github.com/OpenRSI-Foundation/physics-commons/issues/15732)

Compute a one-sided photon test error against arbitrary entangled three-mode inputs for a finite network ensemble. The five-port example has sector acceptance probabilities 1/4, 2/5, 0 and 2/5, with worst case 2/5. **The program optimizes the adversarial input for the given test. It supplies no asymptotic lower bound or improvement over the known test.**

## Input and replay

Run from this directory with Python 3.9 or later.

    python3 -B check.py example.json
    python3 -B test.py

The [checker](check.py) takes one [JSON file](example.json) of at most 1,000,000 bytes. Duplicate and extra keys are rejected. Use JSON integers where integral data are required. Rational scalars can also be strings like "5/7", with a positive denominator and at most 40 digits per component. No decimal literals are used. Exit code zero certifies only the returned statement. Rejection, timeouts or resource limits establish nothing about the open problem. Use external resource limits for untrusted inputs.

## Certificate and justification

**ports** is an integer $N$ from 2 to 6. **ensemble** lists 1 to 8 pairs of positive rational weight and a square array whose rows are the **columns** $v_i$ of an unnormalized real interferometer. Weights sum to one. The columns must be pairwise orthogonal and nonzero with integer entries bounded by $10^6$ in magnitude. Divide each by its Euclidean norm. Independently permute input ports uniformly before applying this network. **upper** is a proposed rational upper bound in $[0,1]$.

Accept exactly the count patterns in the monomial support of
$$
\prod_i\left(\sum_j (v_i)_j x_j\right).
$$
Indeed this polynomial gives the identical-photon output amplitudes up to nonzero normalization factors. A fully symmetric internal state has the same spatial statistics, since every factor permutation fixes it. The test thus has perfect completeness.

For each permutation $\pi$, sum the coefficients on those same accepted monomials in
$$
\prod_i\left(\sum_j (v_i)_j(v_{\pi(i)})_j x_j\right)
$$
and divide by $\prod_i\|v_i\|^2$ to get $c_\pi$. To derive the formula, expand input creation operators into output ports in the bra and ket. A contraction pairs each ket photon $i$ with a bra photon $\pi(i)$ at the same output port and with the same internal label. Summing the common port choice for every pair gives this polynomial, and matching the internal labels gives the permutation operator. Counting each bijective contraction once includes all bosonic factorials. Thus the acceptance effect is $\sum_\pi c_\pi P_\pi$, up to inversion of the permutation convention which preserves cycle type.

Input shuffling averages this effect over conjugation. On the irreducible sector $\lambda$ it is scalar by Schur's lemma. Its normalized trace equals
$$
\frac{\sum_\pi c_\pi\chi_\lambda(\pi)}{\chi_\lambda(1)} .
$$
The code first mixes the class sums according to the ensemble weights. By [Schur–Weyl duality and the Frobenius character formula](https://www.math.purdue.edu/~otsymbal/MA%2059500%20%28Fall%202023%29/MA59500_LectureNotes/Lecture%2029.pdf), precisely the partitions with at most three rows occur. Characters are extracted as the coefficient of $x^{\lambda+(2,1,0)}$ in the Vandermonde determinant times $\prod_r(x_1^r+x_2^r+x_3^r)$ over cycle lengths. Omitting the symmetric sector $(N)$ and maximizing these exact eigenvalues gives the worst error on its orthogonal complement.

## Relation to other work

[#15732](https://github.com/OpenRSI-Foundation/physics-commons/issues/15732) · [#15831](https://github.com/OpenRSI-Foundation/physics-commons/issues/15831)

The known construction in #15831 is stronger than the example. This evaluator can also check real networks outside a prescribed block decomposition. Tests include perfect detection for a balanced two-port beam splitter and the three-port spectator case. The [tests](test.py) cover the sample, input validation and negative controls. This is a local verification tool with no external certification.

## Coverage and comparison

The earlier calculation in [#15732](https://github.com/OpenRSI-Foundation/physics-commons/issues/15732) assumes a common column norm. This implementation permits distinct column norms and checks the worst nonsymmetric sector after taking a rational mixture of input-shuffled networks. Compare the [earlier script](https://github.com/DelicateNorman/one-sided-photon-symmetry/blob/de01a73a243ed8b0b9c080d7245b10c290588418/check.py).

This is a finite test at two to six ports. It does not certify a sequence over growing primes. The five-port example at 2/5 is weaker than the error 1/5 available from [#15831](https://github.com/OpenRSI-Foundation/physics-commons/issues/15831). The asymptotic lower bounds in [#16749](https://github.com/OpenRSI-Foundation/physics-commons/issues/16749) and [#17097](https://github.com/OpenRSI-Foundation/physics-commons/issues/17097) concern general protocols.
