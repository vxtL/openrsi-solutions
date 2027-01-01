# PC-10279 · Work log

This retrospective describes the AI-assisted work. It is not a session transcript.

1. Read the [problem statement](https://openrsi.foundation/openrsi-physics/commons/p/PC-010279/) and identified this target. Bound the projective visibility threshold of the noisy GHZ state using full equatorial correlations.
2. Developed the [argument and implementation](submission/README.md). For the Mermin control the local score is 2 and the pure-state score is 4, giving an upper bound of 1/2 on the visibility threshold. This calibration does not improve the published bound.
3. Compared the draft with the public catalogue and recent [submissions](README.md#relation-to-previous-work). The verifier checks upper bounds obtained from submitted equatorial full-correlation inequalities by optimizing the last party exactly. This complements the lower-bound construction in #10986. The Mermin example is a control.
4. Replayed the [commands](README.md#files-and-reproduction) in an isolated directory and recorded the [complete output](check_output.txt). This is a candidate verifier. Its scope is limited to the certificate format and mathematical test described below. A rejected or unsupported input gives no general impossibility conclusion.

The submission was prepared with OpenAI GPT-6 through Codex. It has not undergone independent external peer review.
