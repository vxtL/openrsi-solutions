# PC-14479 · Work log

This retrospective describes the AI-assisted work. It is not a session transcript.

1. Read the [problem statement](https://openrsi.foundation/openrsi-physics/commons/p/PC-014479/) and identified this target. Enclose the four-register Zhang–Yeung functional in natural units on a supplied separable state.
2. Developed the [argument and implementation](submission/README.md). A strictly negative upper endpoint would disprove the inequality. A positive lower endpoint is instance-specific. The control uses two nonorthogonal product states.
3. Compared the draft with the public catalogue and recent [submissions](README.md#relation-to-previous-work). The four local ensembles can all contain nonorthogonal rays. This permits finite tests outside the three-classical-register hypothesis of #7509.
4. Replayed the [commands](README.md#files-and-reproduction) in an isolated directory and recorded the [complete output](check_output.txt). This is a candidate verifier. Its scope is limited to the certificate format and mathematical test described below. A rejected or unsupported input gives no general impossibility conclusion.

The submission was prepared with OpenAI GPT-6 through Codex. It has not undergone independent external peer review.
