# Work log for PC-91648

Research and checks on 1 January 2027. This is a retrospective summary of the mathematical work and its reproduction, not a full session transcript.

We kept the tilted comparison and conditioned on the local tests before integrating the slack variable. Competing routes within a window lead to an exact exponential-clock recurrence. Averaging over ten starting offsets gives the two exponents. The independent calculation uses additional predecessor constraints on order ideals. We compared all 1,024 ten-step words and 124 shorter words, counted boundary losses, and tested two overstrong proposed factors.

## Checks and limitations

The public files were run in a separate directory. The commands are listed in the [main note](submission/README.md). [Recorded output](check_output.txt) was generated using Python 3.9 standard library. A separate Codex reviewer checked the argument and looked for counterexamples. These are internal checks. No external peer review or formal proof verification is claimed.

The proof uses the cited random-matrix estimate from #17538. Its separate long-run bound can be stronger. The corner comparison against all paths with few turns remains open.

OpenAI Codex with GPT-6 assisted with research, derivation, writing, implementation and testing.
