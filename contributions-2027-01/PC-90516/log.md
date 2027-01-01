# PC-90516 · Work log

This retrospective describes the AI-assisted work. It is not a session transcript.

1. Read the [problem statement](https://openrsi.foundation/openrsi-physics/commons/p/PC-090516/) and identified this target. Compare the unlabelled interchange spectra of two small simple graphs, including disconnected graphs.
2. Developed the [argument and implementation](submission/README.md). The triangle with an isolated vertex and the three-edge path have different fourth return moments, 27 and 17 after division by 4!. The checker can certify equality on other inputs by exact support recovery. Resource exhaustion gives no verdict.
3. Compared the draft with the public catalogue and recent [submissions](README.md#relation-to-previous-work). Matching the initial return moments in #4436 is insufficient for cospectrality. This verifier can certify equality of the entire spectra by a vanishing Hankel pivot and exact moment comparison, or certify inequality at the first mismatch.
4. Replayed the [commands](README.md#files-and-reproduction) in an isolated directory and recorded the [complete output](check_output.txt). This is a candidate verifier. Its scope is limited to the certificate format and mathematical test described below. A rejected or unsupported input gives no general impossibility conclusion.

The submission was prepared with OpenAI GPT-6 through Codex. It has not undergone independent external peer review.
