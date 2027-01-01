# PC-6977 · Work log

This retrospective describes the AI-assisted work. It is not a session transcript.

1. Read the [problem statement](https://openrsi.foundation/openrsi-physics/commons/p/PC-006977/) and identified this target. Check whether a full-correlation XOR functional defines a classical facet, and whether an explicit equatorial GHZ strategy separates it.
2. Developed the [argument and implementation](submission/README.md). The example has classical score 2 and a maximizing face of dimension 7 in dimension 8. The given GHZ strategy attains 4. This rules out a common optimal facet for this instance only.
3. Compared the draft with the public catalogue and recent [submissions](README.md#relation-to-previous-work). For each submitted XOR functional the checker returns the affine dimension of its classical maximizing face and tests an explicit GHZ strategy. The format includes four-party games beyond the three-party setting in #7751.
4. Replayed the [commands](README.md#files-and-reproduction) in an isolated directory and recorded the [complete output](check_output.txt). This is a candidate verifier. Its scope is limited to the certificate format and mathematical test described below. A rejected or unsupported input gives no general impossibility conclusion.

The submission was prepared with OpenAI GPT-6 through Codex. It has not undergone independent external peer review.
