# Conditional logical collision probability by exact coset convolution

[PC-91581](https://openrsi.foundation/openrsi-physics/commons/p/PC-091581/) · [Proposal #15752](https://github.com/OpenRSI-Foundation/physics-commons/issues/15752)

Check a stabilizer code and an admissible iid Pauli law for violation of the logical collision inequality. The five-qubit example has sixteen populated syndromes and collision probability 1295/3968. A separate enumeration reproduces the fraction. **One admissible violation would refute the implication. The supplied example satisfies it.**

## Input and replay

Run from this directory with Python 3.9 or later.

    python3 -B check.py example.json
    python3 -B test.py

The [checker](check.py) takes one [JSON file](example.json) of at most 1,000,000 bytes. Duplicate and extra keys are rejected. Use JSON integers where integral data are required. Rational scalars can also be strings like "5/7", with a positive denominator and at most 40 digits per component. No decimal literals are used. Exit code zero certifies only the returned statement. Rejection, timeouts or resource limits establish nothing about the open problem. Use external resource limits for untrusted inputs.

## Certificate and justification

**m** is the physical qubit count from 1 to 15. **checks** lists $m-k$ length-$m$ words over I, X, Y, Z. The checker requires $k\ge1$ and $m+k\le18$. **weights** specifies the four iid masses in the order I, X, Y, Z as nonnegative integers at most $10^{15}$, normalized by their positive sum $W$. **collision** is the predicted rational result. The noise premise is checked as $2\sum w_i^2\le W^2$.

Encode a Pauli word modulo phase by its two binary vectors $(x,z)$, using both bits for Y. The commutation sign with $(u,v)$ is governed by the parity of $x\cdot v+z\cdot u$. Pairwise commutation and independence are checked before processing the noise. Reducing by successive pivots gives a linear map whose kernel is precisely the check span. Each new basis row has zeros in all previous pivot positions, so reduction never restores a canceled pivot. The syndrome uses the original generators.

The distribution starts with unit mass on zero. At each site xor the current representative with each reduced one-site error and multiply by its weight, merging equal representatives. By linearity the final masses $a_c$ are exactly the sums of original integer weights in the stabilizer cosets, with total $W^m$. Each coset has a definite syndrome because the checks commute. The desired value is
$$
W^{-m}\sum_{s:\,b_s>0}\frac{\sum_{c\mapsto s} a_c^2}{b_s},
\qquad b_s=\sum_{c\mapsto s}a_c .
$$
The code compares the exact result with $2^{-k}$. For the example the tests separately enumerate all $4^5$ error strings and identify a coset by its lexicographically least element under all sixteen stabilizer products.

## Relation to other work

[#15752](https://github.com/OpenRSI-Foundation/physics-commons/issues/15752) · [#15852](https://github.com/OpenRSI-Foundation/physics-commons/issues/15852) · [#16049](https://github.com/OpenRSI-Foundation/physics-commons/issues/16049)

Earlier work covers single-axis checks and broad ensembles. The certificate evaluates an individual code including overlapping checks that use different axes at a site. The [tests](test.py) cover the sample, input validation and negative controls. This is a local verification tool with no external certification.

## Coverage and comparison

The input checks may use mixed axes outside the one-axis result of [#15852](https://github.com/OpenRSI-Foundation/physics-commons/issues/15852) and the special two-check families of [#17421](https://github.com/OpenRSI-Foundation/physics-commons/issues/17421). The checker evaluates an individual code at a specified admissible rational law, including atypical cases not determined by [#17011](https://github.com/OpenRSI-Foundation/physics-commons/issues/17011).

An exact test at one law does not imply a bound uniform in the law. The included five-qubit example is a control, not a violation.
