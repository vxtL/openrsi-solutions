# Research summary for PC-91314

29 December 2026. This is a retrospective work log, not a full session trajectory.

We inspected the proposal, including the meridional index proof, and tested the original method beyond order 48. The trial values were generated with the linked finder using solve(n) for each n from 1 to 128. No upstream implementation is bundled. The trial data are untrusted numerical inputs to an independent verification.

Using the first inverse-Jacobian row gives the contact polynomial. The lower bound on the number of physical sites rules out a nontrivial mass redistribution and removes a separate odd-minor test. We first checked individual orders, then all 128 and the interlacing inequalities. A second run used the files here. The stability argument uses nearest-site projection and a symmetric splitting of one interior orbit. Internal review checked the sign and normalization of the second-order term.

Python 3.12, python-flint 0.9.0 (Arb), and the pinned Zhang–Cui search routine for trial centers. OpenAI Codex (GPT-6) and separate AI subagents performed the research and internal review. Source checks included the Physics Commons catalogue, GitHub issues and the documents cited in [the reading list](README.md#references). No exhaustive priority claim is made.
