# Work log for PC-91656

Research and checks on 1 January 2027. This is a retrospective summary of the mathematical work and its reproduction, not a full session transcript.

Represented each ordered pair of conjugated generators by its nondegenerate plane. We enumerated disjoint entangling layers, then minimized each tuple under free output gates while retaining wire labels. We checked the shell multiplicities and reconstructed signed reversal witnesses. A separate search kept all output labels and tested the midpoint condition. Both witnesses were also checked on every computational basis state.

## Checks and limitations

The public files were run in a separate directory. The commands are listed in the [main note](submission/README.md). [Recorded output](check_output.txt) was generated using Python 3.9 standard library and a C++17 compiler. A separate Codex reviewer checked the argument and looked for counterexamples. These are internal checks. No external peer review or formal proof verification is claimed.

The general 5n question remains open here. The four-wire upper bound uses exhaustive computation. The signed circuit verifier checks individual witnesses only.

OpenAI Codex with GPT-6 assisted with research, derivation, writing, implementation and testing.
