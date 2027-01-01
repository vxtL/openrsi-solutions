# PC-7276 · Work log

This retrospective describes the AI-assisted work. It is not a session transcript.

1. Read the [problem statement](https://openrsi.foundation/openrsi-physics/commons/p/PC-007276/) and identified this target. Verify a facet for the binary four-by-six local polytope and optionally exclude specified representatives.
2. Developed the [argument and implementation](submission/README.md). The lifted CHSH inequality has support value 2 and 512 tight assignments with affine dimension 33. Its invariant differs from that of the supplied positivity facet. The comparison excludes one orbit only.
3. Compared the draft with the public catalogue and recent [submissions](README.md#relation-to-previous-work). The rank test includes all ten marginal coordinates as well as the 24 correlations. It can check candidates outside the full-correlation sector in #11084. An invariant mismatch rules out only the supplied comparisons.
4. Replayed the [commands](README.md#files-and-reproduction) in an isolated directory and recorded the [complete output](check_output.txt). This is a candidate verifier. Its scope is limited to the certificate format and mathematical test described below. A rejected or unsupported input gives no general impossibility conclusion.

The submission was prepared with OpenAI GPT-6 through Codex. It has not undergone independent external peer review.
