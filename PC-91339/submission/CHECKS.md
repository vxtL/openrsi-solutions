# Reproducing the finite calculations

Use Python 3.9 or later. Run the following from the directory containing `verify.py`. On a Unix-like system the final command prints any difference from the reference run.

```sh
python3 -B verify.py > replay.txt
diff -u EXPECTED.txt replay.txt
```

The driver launches each calculation in a fresh process with assertions enabled. It stops on a nonzero exit code. No package installation, network connection, input data file or computer algebra system is required. To inspect just one calculation, run a command such as `python3 -B checks/geometry_regular.py`. Keep the scripts in the same directory because several share polynomial arithmetic.

## Correspondence with the paper

| Program under `checks/` | Sections | What to inspect |
| --- | --- | --- |
| `construction.py` | 1, 11 | All 84 sextic monomials on the 24 rays. Each of the 24 individual deletions fails a moment test. This last check is a control restricted to the construction. |
| `denominators.py` | 2–3 | Polarized moments, block determinants, interpolation constants, the reflected polynomial gcd, and 19 homogeneous valuation comparisons. |
| `reduction.py` | 4–6 | Trace tests, twisted cubic root types, Hilbert function counts, the anchored kernel, and the coefficients at the double scale. |
| `rows.py` | 6, 9 | Explicit tests of the row choices. Two functionals can agree on four specified columns and differ on the fifth. The program also checks the coefficient 9 in the double-scale argument and the precision examples for (6.1). |
| `seams.py` | 5–10 | The subdivision in the plane with coordinates (d/g, f/g), including its faces. The run visits 58 cells and performs 167 strict affine tests, including the three comparisons for (7.6). |
| `valuation_check.py` | 3, 6–10 | Scalar identities and residual tensors, including both coefficient lists in Section 8.4 and the two terminal exceptional values. |
| `geometry_regular.py` | 10.1–10.3 | Build the transverse Gram matrix from the cubic kernel. Check collinearity, direct Sylvester determinants, common factors and obstructions at repeated roots. Test the example C = −1 and b = 0 directly. |
| `geometry_special.py` | 9.3, 10.4 | Weighted tangent calculation and direct eliminations at C = 1 and C = 5. Check both diagonal entries in the zero-cubic branch before substituting the value of b squared, and all three pivots at their original scales in the last branch. |
| `geometry_kernel.py` | 4, 6–7, 9.2 | Recompute the twisted cubic coefficients, the two corrected pairings in Lemma 6.1, low-order kernel corrections and the fourth-order cancellation after the two lifts. |
| `length9.py` | 9.1, 9.3 | A nine-dimensional test algebra satisfies one tangent test and fails a further pairing. This illustrates why the extra condition is needed. |

## Reading the output

All polynomial lists shown for univariate obstructions are in ascending degree order. Coefficients in the residue field are represented by integers from 0 to 22. A monic rescaling of a polynomial leaves its zero set unchanged. The two coefficients of the extension-field obstruction are represented in the basis 1, C, so the list `[17, 11]` represents 17 + 11C. In the regular calculation, D denotes the determinant written as Delta in Section 10.

The direct resultants in B have degrees 110 and 150 in C. After removal of the excluded factors, the gcd has multiplicities 1, 4, 4 and 8 in the order of the four rows in Section 10.3. The final reductions at the roots use the original necessary equations. Treating the gcd alone as a contradiction would miss the multiple-root case.

## Additional checks in version 3

**Precision in (6.1).** On a diagonal with $B=T=z$ and $P=0$, the anchored kernel before the original error is

$$
\frac{20(1+z)^3-(20-12z)^2/20}{(1-z/7)^2}.
$$

Its coefficient of $z^5$ is $3456/1715$, which reduces to 4. Take $\pi^{12}=23$ and $z=\pi=hb$. For $h=\pi^2$ and $b=\pi^{-1}$ the tail has valuation 5, below the required threshold of 8. For $h=\pi$, $b=1$, dividing each of the two rows by $\pi$ lowers that valuation to 3, below 4. The original diagonal error satisfies the required bound in both examples. With $h=\pi$, $b=1$ and no division, the tail has valuation 5, strictly above 4. These are scalar checks on truncation. The proof verifies integrality at each change of scale.

**Rows in Lemma 6.1.** The check uses independent indeterminates $\alpha,\beta$ in the special model. It reconstructs the normalized kernel, checks the orders of the four cross rows and subtracts $h\alpha$ times the second coefficient row from the fifth. The two cubic coefficients are $7-96\alpha$ and $1+84D_1^2(\beta-\alpha)$ over the residue field. Their common zero is $(19,1)$. This check illustrates the row calculation. The argument for general columns is in the proof.

**Completing the square in (7.6).** The diagonal corrections have orders $5v(r)$ and $2v(h)-v(r)$ relative to thresholds $2v(r)$ and $v(h)$. The mixed correction has order at least $v(h)+2v(r)$ relative to $v(hr)$. The program checks the three strict comparisons on the applicable cell. The orders themselves follow from the displayed expression for $L_*$.

**Zero cubic coefficient in Section 10.4.** With $w=j=0$, direct substitution of $p=3$ for $C=5$ and $p=5$ for $C=1$ leaves $19+8b^2$ and $3+8b^2$, respectively. The script verifies these identities first. It then substitutes $b^2=7$ and $b^2=9$ to get 6 in both cases.

## Interpreting the remaining checks

For the repeated-root example C = −1 and b = 0, all three eliminants vanish. At u = 6 the original minor Q46 is 15 for every choice of w and v. The corresponding table entry 3 in Section 10.3 is the obstruction after pseudo-reduction. These quantities have different normalizations.

In the last branch of Section 10.4, the substitution check represents 1/u by an auxiliary variable and reduces by its defining relation. The coefficients of v, w and d before normalization are 7, 15 and 15 modulo 23. The test also checks all six expressions for the unknowns, the two terminal equations, and their coprimality.

The exponent checks use exact fractions. They partition the normalized triangle by homogeneous linear forms. The number of cells counts pieces of this subdivision, including boundaries. It imposes no upper bound on the ramification index. The derivation of the relevant precision estimates and the applicability of each row operation are parts of the written argument.

## Earlier size bound

The separate [interval verifier by Huai-Ming Yu](https://github.com/hmyuuu/OP/blob/211d251b7607d30986e3f443f196da3c10d66f4c/problems/pc-091339-qubit-3-design-below-24/verify_all.py) at revision `211d251b7607d30986e3f443f196da3c10d66f4c` requires NumPy. It is external to this package. A separate run of `python3 -I -B verify_all.py` using Python 3.12.14 and NumPy 2.3.5 gave 59 passes and zero failures. The transcript matched the [reference output](https://github.com/hmyuuu/OP/blob/211d251b7607d30986e3f443f196da3c10d66f4c/problems/pc-091339-qubit-3-design-below-24/verification_output.txt) byte for byte. The checks include controls and a numerical cross-check. The 22-point exclusion depends on the certified interval bounds in Yu's Theorem 3. The proof of Theorem 1.1 here is independent of that result.

| File from the cited revision | SHA-256 of the local copy |
| --- | --- |
| `verify_all.py` | `8ec3af2ac7bdcb1176db15ad9fa686cfda8859b70ecb68ae86e526efe0878bcb` |
| `verification_output.txt` | `a7f542c7c8215256e5cea24df5fae5759cf8bd1c1b4cfed060d367d49b68b900` |
