# A one-variable certificate for the full 2-by-n cross-cut score

For [PC-90138](https://openrsi.foundation/openrsi-physics/commons/p/PC-090138/) the original [#1730](https://github.com/OpenRSI-Foundation/physics-commons/issues/1730) already supplies a general box checker. This version eliminates all but **one** paired-family parameter for the open case $m=2$, with $3\le n\le9$ in the implementation. It checks every cross pair on an arbitrary pure input. It neither assumes a matching nor invokes the [restricted results](https://github.com/OpenRSI-Foundation/physics-commons/issues/2011). No successful violation is known here.

Input is a single array of $2^{n+2}$ [real,imaginary] integer pairs for the nonzero state vector with the first two, most significant qubits on side A. Use a common scale. The W-state sample has $P=13/25$, exact score $24/25$ and should fail.

## Concurrence

Work with unnormalized reduced matrices and let $D$ be the squared vector norm. The ordered spin-flip eigenvalues are real and nonnegative because the product of the two positive semidefinite matrices has the same characteristic polynomial as its positive sandwich. Its largest eigenvalue is at most $D^2$ by the norm bound. Newton identities give exact polynomial coefficients. For a real-rooted polynomial the number of roots strictly above $s$ equals the sign variation of the coefficients after a shift by $s$, omitting zeros. Indeed Descartes' two bounds, applied to both signs, sum to at most the degree after removing zeros at the origin, and all remaining roots are real. Bisection against $s=D^2 t^2$ thus bounds each normalized square root within $2^{-56}$, including multiplicities and zero eigenvalues. A lower bound for the largest and upper bounds for the other three give a lower bound for the concurrence in the question. Summing their squares gives $y_0$.

## Eliminating the optimization

Write $x=2a_1^2$ and $q=(1-x)^2+x^2/2-P=2a_0^2a_2^2$. The exact feasible domain is $0\le x\le1$, $q\ge0$, $r=(1-x)^2-2q\ge0$. The quadratic with sum of roots $1-x$ and product $q/2$ then has two real nonnegative roots, recovering $a_0^2,a_2^2$. The paired score is
$$
4x(1-x+\sqrt{2q}).
$$
Consequently strict separation everywhere is equivalent to
$z=y_0-4x(1-x)>0$ and $z^2-32x^2 q>0$ on the feasible set. The script represents the four polynomials in the degree-four Bernstein basis, using the identity $x^i=\sum_j\binom{j}{i}\binom{4}{i}^{-1}B_{j,4}(x)$ for $j\ge i$. Exact midpoint subdivision uses de Casteljau averaging. The convex-hull property proves exclusion or both strict tests over a whole closed interval. A feasible failing endpoint or exhausting depth 192 or 20,000 nodes is inconclusive. Strict separation survives sufficiently fine subdivision if resource limits are removed, by compactness.

Run `python3 -I -B check.py candidate.json` in this directory. The file must be a single UTF-8 JSON document of at most one MiB. Only integer number literals of at most 100 digits are supported. Exit 0 indicates that the stated certificate test passed, 1 that no such conclusion was certified, and 2 invalid or unsupported input. Prepared with OpenAI Codex.
