# PC-91526 · Work log

This retrospective describes the AI-assisted work. It is not a session transcript.

1. Read the [problem statement](https://openrsi.foundation/openrsi-physics/commons/p/PC-091526/) and identified this target. Testing pure vectors with arbitrary Gaussian-rational amplitude ratios for a strict improvement.
2. Developed the [argument and implementation](submission/README.md). Integer Pauli sums determine the candidate fourth moment. Reduction modulo the spike cubic and the determinant of multiplication determine the exact sign of the gap, including equality.
3. Compared the draft with the public catalogue and recent [submissions](README.md#relation-to-previous-work). The rank-two and rank-three results restrict the class of stabilizer decompositions. This test imposes no stabilizer-rank bound on the input and decides the comparison exactly for Gaussian-rational amplitude ratios.
4. Replayed the [commands](README.md#files-and-reproduction) in an isolated directory and recorded the [complete output](check_output.txt). This is a candidate verifier. Its scope is limited to the certificate format and mathematical test described below. A rejected or unsupported input gives no general impossibility conclusion.

The submission was prepared with OpenAI GPT-6 through Codex. It has not undergone independent external peer review.
