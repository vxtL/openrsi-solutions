# PC-91359 · Work log

This retrospective describes the AI-assisted work. It is not a session transcript.

1. Read the [problem statement](https://openrsi.foundation/openrsi-physics/commons/p/PC-091359/) and identified this target. Certify a separating Bell functional for rational planar measurement lists, optimizing the two state coefficients jointly.
2. Developed the [argument and implementation](submission/README.md). The two-setting control has squared ratio exactly one at highly unequal coefficients.
3. Compared the draft with the public catalogue and recent [submissions](README.md#relation-to-previous-work). The checker optimizes both state coefficients over the full disk for each submitted Bell functional and rational pair of measurement lists. Lists can exceed four settings on both sides, so the search extends beyond #14906. Only a strict separation is a counterexample.
4. Replayed the [commands](README.md#files-and-reproduction) in an isolated directory and recorded the [complete output](check_output.txt). This is a candidate verifier. Its scope is limited to the certificate format and mathematical test described below. A rejected or unsupported input gives no general impossibility conclusion.

The submission was prepared with OpenAI GPT-6 through Codex. It has not undergone independent external peer review.
