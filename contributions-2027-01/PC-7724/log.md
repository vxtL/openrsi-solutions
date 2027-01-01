# PC-7724 · Work log

This retrospective describes the AI-assisted work. It is not a session transcript.

1. Read the [problem statement](https://openrsi.foundation/openrsi-physics/commons/p/PC-007724/) and identified this target. Check a strict negative expectation of the partial transpose on the canonical c=0 line within the one-copy undistillable window.
2. Developed the [argument and implementation](submission/README.md). An alternating numerical search suggested the integer control. Replaying it needs no numerical optimizer. At D=3, p=4/7 and two copies the negative sign confirms distillability at the known endpoint. It gives no answer in an entire neighborhood of 1/2.
3. Compared the draft with the public catalogue and recent [submissions](README.md#relation-to-previous-work). The checker evaluates supplied real Schmidt-rank-two witnesses at fixed parameters. The exclusion window in #9400 is a lower bound on the location of any positive test, not the criterion used here.
4. Replayed the [commands](README.md#files-and-reproduction) in an isolated directory and recorded the [complete output](check_output.txt). This is a candidate verifier. Its scope is limited to the certificate format and mathematical test described below. A rejected or unsupported input gives no general impossibility conclusion.

The submission was prepared with OpenAI GPT-6 through Codex. It has not undergone independent external peer review.
