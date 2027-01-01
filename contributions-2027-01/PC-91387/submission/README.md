# Residual certificates for mixed-state list discrimination

[PC-91387](https://openrsi.foundation/openrsi-physics/commons/p/PC-091387/), [proposal](https://github.com/OpenRSI-Foundation/physics-commons/issues/13624), [two-eigenvalue result](https://github.com/OpenRSI-Foundation/physics-commons/issues/14616) and [weighted projections](https://github.com/OpenRSI-Foundation/physics-commons/issues/15730). The tool checks strict violations for mixed ensembles, with no invertibility, spectral or symmetry promise.

Supply k and states, an array of $3\le N\le9$ groups, each a nonempty list of nonzero columns with entries [real,imaginary] in integers. Each column has the same dimension at most 24, with at most 24 columns overall. Write $X_i$ for a group's column matrix. Weighted states are $X_i X_i^*$ divided by the **common** sum of traces. Never scale groups separately. All output scores omit this common divisor. The roots array contains one positive semidefinite candidate $Y/D$ for the full Gram square root and one for each size-k list in lexicographic order, using keys Y (a Hermitian integer-pair matrix) and denominator (positive integer). Concatenate the selected columns in input order. To prepare this array, the optional NumPy helper takes a file with just k and states. For example,

    python3 -I -B make_roots.py mixed.json > candidate.json
    python3 -I -B check.py candidate.json

The helper is untrusted. A poor approximation can make the result inconclusive. The bundled mixed sample and the four identical states are negative controls. No violating witness is claimed.

## Why the bounds work

For a selected concatenation $X$, let $G=X^*X$. By a singular value decomposition, $X^*(XX^*)^{-1/2}X=\sqrt G$ with the support convention. The squared Frobenius norm of the $(i,j)$ block is precisely the contribution of state $i$ to output $j$. Thus the error is the sum of squared entries outside the diagonal **label blocks**, including all columns of the same state in a single block.

The checker proves $Y\succeq0$ by Schur complements and bounds $\|D^2 G-Y^2\|_{\rm op}$ by a Hermitian absolute row sum $R$ with complex moduli rounded up by the sum of component moduli. By operator monotonicity of the square root,
$D\sqrt G\preceq\sqrt{Y^2+RI}\preceq Y+\sqrt R I$, and conversely with the two matrices exchanged. In dimension $n$, their Frobenius distance is at most $\delta=\lceil\sqrt{nR}\rceil$. Deleting diagonal blocks contracts this distance. The resulting squared norms therefore differ by at most $\delta(2\lceil\|Y\|_F\rceil+\delta)$. Divide by $D^2$ to get certified error intervals.

Use the full lower endpoint $L$ and the sum of list upper endpoints divided by $\binom{N-2}{k-2}$, called $B$. With $u=(N-k)/N$, acceptance requires $L-(1+u)B>0$ and $(L-(1+u)B)^2>4uB^2$. This certifies exactly the required strict direction even if some list has zero error.

Run `python3 -I -B check.py candidate.json` in this directory. The file must be a single UTF-8 JSON document of at most one MiB. Only integer number literals of at most 100 digits are supported. Exit 0 indicates that the stated certificate test passed, 1 that no such conclusion was certified, and 2 invalid or unsupported input. Prepared with OpenAI Codex.
