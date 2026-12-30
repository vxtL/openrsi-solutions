# Work log for PC-91339

This retrospective summary follows dated research notes from 30 December 2026. The times are milestones in Beijing time (UTC+8). This document is not a full AI session transcript.

## Searching for an obstruction

**13:06–16:33.** We started from [Yu’s complementary vectors](https://github.com/OpenRSI-Foundation/physics-commons/issues/13616). For 23 points the complementary projection has rank three. Searches using symmetry, stationary polynomials and configurations with three fixed anchors gave restrictions on possible real solutions. These approaches left isolated algebraic configurations unresolved. The submitted proof does not require these preliminary exclusions.

**16:55–17:10.** Working at the prime 23 made it possible to control the pairings by their valuations. The argument first excluded negative valuations, then considered the rank after reduction. The surviving rank-one case directed attention to the elementary divisors of the sample lattice. Bounds for small ramification indices alone were insufficient.

**17:30–17:47.** Low-order calculations for exponents (1,2,3) led to an analysis of rescaled coefficient rows. The proportional pattern (2,4,6) required both transverse cubic terms. Retaining products of weight up to six in a finite local algebra led to the general case split in Sections 6–10. The final elimination tests the original equations at exceptional roots.

## Checks and revisions

**18:02–18:28.** Counterexample searches and independent recomputations exposed a missing cross term in an earlier Schur complement calculation. The calculation was corrected before the first English manuscript. The proof was organized around the lattice exponents, with the 23-point argument separated from the minimum-size corollary.

**18:46–19:04.** Two AI reviewers independently examined each of the first two manuscripts. The second pair highlighted the integrality needed when truncating the series in (6.1). Version 3 distinguishes this condition from the error estimate after changing rows. It also details the fifth-row adjustment, the two successive lifts in Section 9 and the exceptional substitutions in Section 10. See the [revision notes](submission/REVISIONS.md).

**Release checks.** The ten programs in the supplement were run on Python 3.9.6 and 3.12.14. Both outputs agree byte for byte with the [reference transcript](check_output.txt). The exact arithmetic checks cover selected finite steps. The general valuation and local algebra arguments require expert review. The separate replay of Yu’s size-22 certificate is described in [Appendix A.3](submission/qubit23-v3.pdf) and the [computation guide](submission/CHECKS.md#earlier-size-bound).

OpenAI Codex and AI subagents participated throughout the derivation, programming, internal review and writing. No external peer review is claimed.
