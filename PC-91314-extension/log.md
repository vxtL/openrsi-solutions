# PC-91314 · Work log

This retrospective summary describes AI-assisted research using OpenAI Codex and subagents. It is not a complete timestamped session transcript. No external expert review of this extension is claimed.

## Analytic work

The starting points were the lower bound on the number of positions in the [original note](https://github.com/DelicateNorman/short-positive-solenoid/blob/5ae0290e63d85cac99ea0c7f99ee2b5637f1d559/proof.md) and the contact method in [the earlier partial result](https://github.com/OpenRSI-Foundation/physics-commons/issues/13488). The investigation separated the feasibility question from the minimum-length question.

For feasibility, the key difficulty with continuing the exponent was the possibility of losing a pair of sites to infinity. Changing the normalized weights isolates a boundary case with one missing quadratic equation. Subtracting a harmonic quadratic in the meridional plane gives a count that excludes it. The logarithmic endpoint can be handled by residues and a real phase system. The length estimates came from a separate study of continuation in a strip. For this submission the arguments were consolidated, with a fresh check of signs, constants and the role of symmetry.

Other attempts used real roots, contact coefficients, matrix elimination and asymptotic estimates. They did not yield a proof covering all orders. The claims here do not depend on those attempts.

## Finite work

Trial arrays were obtained by Newton iteration using the initialization of [Zhang and Cui](https://github.com/DelicateNorman/short-positive-solenoid/blob/5ae0290e63d85cac99ea0c7f99ee2b5637f1d559/finder.py). Earlier local computations certified successively larger ranges. Two checks at the upper end used direct polynomial division and elimination. A row-range mistake in a separate exploratory test of small compressed systems was fixed and those tests were repeated. That test is not used in this package.

The release verifier evaluates Taylor data by a two-step recurrence, bounds derivative variation throughout the box, and constructs the contact via a first inverse row. The entire listed set was checked again in batches, including order 128 for the interlacing boundary. All input decimal numbers are subject to verification. The script and data are included so that a reader can repeat the finite checks without relying on a search routine or on a trajectory.
