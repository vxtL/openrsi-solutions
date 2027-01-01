# PC-91387 · Work log

This retrospective describes the AI-assisted work. It is not a session transcript.

1. Read the [problem statement](https://openrsi.foundation/openrsi-physics/commons/p/PC-091387/) and identified this target. Strict violations for ensembles with mixed states and singular list Gram matrices.
2. Developed the [argument and implementation](submission/README.md). A certificate supplies positive semidefinite approximations to the full and list Gram square roots. Exact residual bounds enclose all off-label errors. The final strict comparison uses the original weights and no floating-point decision.
3. Compared the draft with the public catalogue and recent [submissions](README.md#relation-to-previous-work). The spectral and projection hypotheses of the earlier theorems are unnecessary for this finite witness test. It certifies errors on each list with the original priors, including singular Gram matrices and unequal mixed-state weights.
4. Replayed the [commands](README.md#files-and-reproduction) in an isolated directory and recorded the [complete output](check_output.txt). This is a candidate verifier. Its scope is limited to the certificate format and mathematical test described below. A rejected or unsupported input gives no general impossibility conclusion.

The submission was prepared with OpenAI GPT-6 through Codex. It has not undergone independent external peer review.
