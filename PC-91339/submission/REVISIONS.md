# Third English draft

30 December 2026. The two internal reviews of version 2 identified one missing qualification and five places where an intermediate calculation or a more precise statement would help the reader. The theorem, the corollary, their hypotheses, and all numbered equations retain their previous numbering. Page references below refer to version 3.

## Precision of the fourth-order expansion

**Section 6, p. 16.** The original error term in (5.1) and the tail of the geometric series require separate estimates. The opening paragraph now specifies the integral tensor square and the required integrality of the monomial readings after changes of rows. Under these conditions the discarded series contributes $O(h^5)$. The transformed original error must separately be $o(h^4)$. The scalar tests in [CHECKS.md](CHECKS.md) illustrate how either loss of integrality can invalidate the tail estimate.

For the applications with divided rows, Section 7.3 uses monomials in $T,Y,Z$, Section 7.5 passes to the full dual of a finite free algebra, Section 8.5 checks integrality inductively, and Section 9.2 uses the integral dual of the sample lattice. The error bounds at those scales are unchanged.

## Clarifications in the proof

| Location | Revision |
| --- | --- |
| Lemma 6.1, p. 18 | After the general calculation, a special model illustrates the exact correction to the fifth coefficient row. The two Schur corrections have order at least four. Both third-order equations are displayed, including the term that would be lost by taking coefficients directly. |
| Section 6.2, pp. 18–19 | The four evaluation columns have rank two modulo the linear columns. Their dual readings span a totally isotropic subspace, so the reduced pairing vanishes there. |
| Section 7.4, p. 25 | In (7.6) the two diagonal corrections remain in the unit coefficients. Only the mixed correction from completing the square is discarded modulo $hr$. The diagonal matrix remains invertible under the stated perturbation. |
| Sections 9.1–9.3, pp. 30–34 | For both lifts, the basis contains the constant column and the added columns are adjusted to vanish at the anchor. The other dual rows annihilate the constant exactly. The first pivot in $G$ is distinguished from the three-pivot block in $G_*$. The proof still establishes generation before using a univariate basis. |
| Section 10.4, p. 36 | For $Z_3=0$, give the $(5,5)$ entries after the separate substitutions for $p,w,j$ and before imposing the quadratic constraint on $b$. Both branches then give the nonzero value 6. |

## Verification and provenance

The [computational guide](CHECKS.md) describes the additional tests in four of the ten programs. The [reference transcript](EXPECTED.txt) includes the new intermediate values. Appendix A.3 records both rounds of internal AI review. The proof of Theorem 1.1 on p. 37 concerns 23 gates. Only the minimum-size corollary on p. 38 invokes Yu's external size-22 certificate. The internal reviews of version 2 did not independently verify that certificate. This draft has not been submitted or externally peer reviewed.
