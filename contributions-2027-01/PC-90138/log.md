# PC-90138 · Work log

This retrospective describes the AI-assisted work. It is not a session transcript.

1. Read the [problem statement](https://openrsi.foundation/openrsi-physics/commons/p/PC-090138/) and identified this target. Strict violations with two qubits on the smaller side and three to nine on the other.
2. Developed the [argument and implementation](submission/README.md). Eliminating the two extreme paired amplitudes reduces the paired envelope to one variable. Exact Bernstein subdivision proves separation from a certified lower bound using all cross-cut spin-flip spectra.
3. Compared the draft with the public catalogue and recent [submissions](README.md#relation-to-previous-work). For two qubits on the smaller side, eliminating both outer amplitudes reduces the paired optimization to polynomial inequalities on one compact interval. This gives a separate Bernstein certificate with all cross-cut contributions retained.
4. Replayed the [commands](README.md#files-and-reproduction) in an isolated directory and recorded the [complete output](check_output.txt). This is a candidate verifier. Its scope is limited to the certificate format and mathematical test described below. A rejected or unsupported input gives no general impossibility conclusion.

The submission was prepared with OpenAI GPT-6 through Codex. It has not undergone independent external peer review.
