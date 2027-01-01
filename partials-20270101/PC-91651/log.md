# Work log for PC-91651

Research and checks on 1 January 2027. This is a retrospective summary of the mathematical work and its reproduction, not a full session transcript.

Started with alternating binomial weights and reduced the cross terms to a pair of polynomial moment systems. An earlier, more widely spaced choice gave coefficient 3.96. Using a period-eight sequence on each parity and interlacing two grids permits a transverse correction on a cube. We derived the tail estimates and then tested the finite interval. An early upward rounding scale of 240 binary places was too coarse at large negative exponents. The final program uses 500 places. Independent checks compared the weight formula, reduction factors, signs, residues, grid bounds and the transition at 250.

## Checks and limitations

The public files were run in a separate directory. The commands are listed in the [main note](submission/proof.md). [Recorded output](check_output.txt) was generated using Python 3.9 standard library. A separate Codex reviewer checked the argument and looked for counterexamples. These are internal checks. No external peer review or formal proof verification is claimed.

The construction proves existence with continuous phases. The programs certify sufficient inequalities and do not compute exact phase values. The optimal liminf remains unknown.

OpenAI Codex with GPT-6 assisted with research, derivation, writing, implementation and testing.
