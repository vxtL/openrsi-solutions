# PC-91634 · Work log

This retrospective describes the AI-assisted work. It is not a session transcript.

1. Read the [problem statement](https://openrsi.foundation/openrsi-physics/commons/p/PC-091634/) and identified this target. Check every five-party reduction of a sparse candidate state, or run the same exact calculation at lower strength.
2. Developed the [argument and implementation](submission/README.md). The example has 243 nonzero amplitudes. All 330 four-party reductions are maximally mixed. The same candidate fails at strength five.
3. Compared the draft with the public catalogue and recent [submissions](README.md#relation-to-previous-work). The checker tests explicit amplitudes, including coherences, rather than just the support bounds of #16537 or rank obstructions in #16179 and #16566. A positive answer requires all 462 five-party reductions to pass.
4. Replayed the [commands](README.md#files-and-reproduction) in an isolated directory and recorded the [complete output](check_output.txt). This is a candidate verifier. Its scope is limited to the certificate format and mathematical test described below. A rejected or unsupported input gives no general impossibility conclusion.

The submission was prepared with OpenAI GPT-6 through Codex. It has not undergone independent external peer review.
