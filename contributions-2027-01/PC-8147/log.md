# PC-8147 · Work log

This retrospective describes the AI-assisted work. It is not a session transcript.

1. Read the [problem statement](https://openrsi.foundation/openrsi-physics/commons/p/PC-008147/) and identified this target. Check all coefficients of the twist polynomial on a small box by independent enumeration.
2. Developed the [argument and implementation](submission/README.md). Of the 229 tilings of the 3 by 3 by 2 box, 227 have twist zero and one each has twist +1 and −1. This finite reference uses exponential enumeration and gives no polynomial complexity bound.
3. Compared the draft with the public catalogue and recent [submissions](README.md#relation-to-previous-work). For boxes of even volume at most 28 the checker recomputes every signed twist count by direct enumeration. This gives a reference for testing the modular counts and signed moments of #14744 and #17547 on small inputs, with no claim of polynomial complexity.
4. Replayed the [commands](README.md#files-and-reproduction) in an isolated directory and recorded the [complete output](check_output.txt). This is a candidate verifier. Its scope is limited to the certificate format and mathematical test described below. A rejected or unsupported input gives no general impossibility conclusion.

The submission was prepared with OpenAI GPT-6 through Codex. It has not undergone independent external peer review.
