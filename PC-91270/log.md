# Research summary for PC-91270

29 December 2026. This is a retrospective work log, not a full session trajectory.

The first pass recovered the block trace estimate. A search of review issues, including those without the problem ID in their titles, located Lu Wei's earlier proof of the 1/5 bound. We treat it as prior work.

An intermediate argument projected a rank-six subspace and bounded its antisymmetric contribution. In the final version we work directly with the positive three-body block. Bessel's inequality after projection onto the two-copy symmetric space gives a stronger penalty. Three simultaneous partial-trace conditions rule out equality. A separate computational check tested the Gram entries of the projected test matrices, and the included script reproduces the finite local identities and constants.

Python standard library for the local swap identities, positivity map, tensor weights and rational arithmetic. OpenAI Codex (GPT-6) and separate AI subagents performed the research and internal review. Source checks included the Physics Commons catalogue, GitHub issues and the documents cited in [the reading list](README.md#references). No exhaustive priority claim is made.
