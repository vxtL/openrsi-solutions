# PC-91314 · Minimum loop count at all orders and 98 new shortest-winding certificates

A partial solution to [the flat-center solenoid problem](https://openrsi.foundation/openrsi-physics/commons/p/PC-091314/). The windings are arbitrary nonnegative finite Borel measures on the axis. The common loop radius is one. Put $N=n+1$ and $\ell=(2/\pi)\log N$.

## What is proved

1. **Every order.** There exists a symmetric positive flat winding on exactly $N$ distinct positions. If $\mu$ is any feasible winding on exactly $N$ positions, its support half-length satisfies
$$
 \ell-0.79<L_n\le L(\mu)<\ell+1.07,
$$
where $L_n$ allows all windings. Thus the possible saving from allowing more positions is less than 1.86 radii in half-length. The [analytic proof](EXISTENCE.md) deforms the kernel exponent from a logarithmic endpoint. It treats the length bounds by strip continuation and a count of complex zeros.
2. **Specific orders.** For each $129\le n\le224$ and separately $n=256,320$, the shortest winding exists, is unique and has exactly $N$ positions. The optimal positions interlace strictly between consecutive orders from 128 to 224. The calculation verifies strict positivity and strict log concavity of the contact quotient coefficients at all these orders, including the rechecked order 128. For example,
$$
 3.48370400349147663<L_{224}<3.48370400349147664,\qquad
 3.70973713620043924<L_{320}<3.70973713620043925 .
$$

The first statement concerns feasibility at the minimum number of positions. Whether the shortest winding is unique with this number of positions at **every** order remains open here. No interpolation across missing orders is used.

## Why the interval test proves the unrestricted minimum

Let $K(x)=(1+x^2)^{-3/2}$ and $t=(1+x^2)^{-1}$. The [calculation and its error bounds](submission/ORDERS.md) give a feasible array with $N$ signed positions and folded nodes $t_i$. Write $L=\sqrt{1/t_1-1}$. The polynomial $q=\sum_{j=1}^n v_j b_j$ has $b_j=K^{(2j)}/((2j)!K)$ and is nonpositive on $[t_1,1]$, with zeros precisely at the folded nodes. The coefficients come from the negative first row of the inverse Jacobian. In particular the contact is exact, even though the roots are specified by intervals.

Every feasible measure supported on $[-L,L]$ satisfies $\int q(t(x))K(x)\,d\mu(x)=0$ by its even derivative equations. Its support is therefore contained in the same $N$ signed positions. Section 2 of the [analytic proof](EXISTENCE.md) requires at least $N$ positions without imposing symmetry. Moreover the matrix of all derivative constraints of orders $0,\ldots,2n+1$ at these positions has independent columns. Otherwise the positive row of order zero forces any nonzero real relation to have both signs. Moving the currents along that relation until one first vanishes gives a feasible winding on fewer positions. This contradiction proves that every competing winding of half-length at most $L$ is the constructed winding.

## Reproduce the finite part

Use Python 3.12 with python-flint 0.9.0. From this directory run

~~~sh
python3 -m pip install python-flint==0.9.0
python3 -B submission/verify.py --jobs 2
~~~

For a quick check append the two orders 128 and 129. The [verifier](submission/verify.py) uses [decimal trial points](submission/centers.json) as untrusted input. It checks existence in a small box, the contact, the coefficient inequalities and the interlacing comparisons with real ball arithmetic. See [the full numerical output](submission/output.txt) and [the verification summary](check_output.txt). There is no official automated checker for the conjecture. The general existence theorem and length bounds have a separate analytic proof.

## Relation to previous work

- [Zhang and Cui, original question](https://github.com/OpenRSI-Foundation/physics-commons/issues/12114), [proof](https://github.com/DelicateNorman/short-positive-solenoid/blob/5ae0290e63d85cac99ea0c7f99ee2b5637f1d559/proof.md) and [search](https://github.com/DelicateNorman/short-positive-solenoid/blob/5ae0290e63d85cac99ea0c7f99ee2b5637f1d559/finder.py). They obtained the lower count, the logarithmic length law and certificates for orders 1 through 48. Their meridional argument and initialization are important inputs here.
- [Previous partial solution #13488](https://github.com/OpenRSI-Foundation/physics-commons/issues/13488) and [its proof](https://github.com/vxtL/openrsi-solutions/blob/77c1775e0bd3b1ceeaaebaf2f4c4da80d574af2d/PC-91314/PROOF.md) covered orders through 128 and stability. The present extension uses the same dual principle, a new implementation for larger orders and a separate all-order existence argument.
- [NIST DLMF, generating function](https://dlmf.nist.gov/18.12.E4) and [differential equations](https://dlmf.nist.gov/18.8) for the classical orthogonal polynomials.

The [work log](log.md) records the use of OpenAI Codex, internal reviews and the limits of the result.
