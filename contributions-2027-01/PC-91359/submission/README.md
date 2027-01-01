# Bell witnesses optimized over the full CHSH disk

[PC-91359](https://openrsi.foundation/openrsi-physics/commons/p/PC-091359/) · [Proposal #13201](https://github.com/OpenRSI-Foundation/physics-commons/issues/13201)

Certify a separating Bell functional for rational planar measurement lists, optimizing the two state coefficients jointly. The two-setting control has squared ratio exactly one at highly unequal coefficients. **Only a squared ratio strictly above one disproves locality. Equality leaves the general question open.**

## Input and replay

Run from this directory with Python 3.9 or later.

    python3 -B check.py example.json
    python3 -B test.py

The [checker](check.py) takes one [JSON file](example.json) of at most 1,000,000 bytes. Duplicate and extra keys are rejected. Use JSON integers where integral data are required. Rational scalars can also be strings like "5/7", with a positive denominator and at most 40 digits per component. No decimal literals are used. Exit code zero certifies only the returned statement. Rejection, timeouts or resource limits establish nothing about the open problem. Use external resource limits for untrusted inputs.

## Certificate and justification

**alice** and **bob** list respectively 1 to 18 and 1 to 80 pairs of rational coordinates. Each pair must have squared length one. **weights** is a nonzero rectangular integer matrix $W$ with the matching shape and entries of absolute value at most $10^{12}$. **lower_squared** is a nonnegative rational threshold.

For the local sign-product polytope the supporting value is
$$
L=\max_{u_i=\pm1}\sum_j\left|\sum_i W_{ij}u_i\right|.
$$
Indeed Bob chooses the sign of each column sum independently. Reversing all signs on both sides fixes the last Alice sign to one without loss. The checker enumerates the remaining signs in reflected Gray order. The changed coordinate at step $k$ is the exponent of two dividing $k$. Only one weighted row needs updating at each step.

Write the lists as $(x_i,y_i)$ and $(z_j,t_j)$. The proposed correlations give score $cA+sB$ with $A=x^\top Wz$ and $B=y^\top Wt$. Over $c^2+s^2\le1$ its maximum is $\sqrt{A^2+B^2}$ by Cauchy–Schwarz, including the zero case. A positive excess of $A^2+B^2$ over $L^2$ gives a state witness via $(c,s)=(A,B)/\sqrt{A^2+B^2}$. The example uses the CHSH matrix with $L=2$ and $(A,B)=(798,80)/401$.

## Relation to other work

[#13201](https://github.com/OpenRSI-Foundation/physics-commons/issues/13201) · [#14638](https://github.com/OpenRSI-Foundation/physics-commons/issues/14638) · [#14888](https://github.com/OpenRSI-Foundation/physics-commons/issues/14888) · [#14906](https://github.com/OpenRSI-Foundation/physics-commons/issues/14906) · [#16065](https://github.com/OpenRSI-Foundation/physics-commons/issues/16065)

Known results already exclude small lists, including the control. The code allows more than four settings on both sides and has an arbitrary integer weight matrix. The [tests](test.py) cover the sample, input validation and negative controls. This is a local verification tool with no external certification.
