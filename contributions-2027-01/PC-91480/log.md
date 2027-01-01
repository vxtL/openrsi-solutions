# PC-91480 · Work log

This retrospective describes the AI-assisted work. It is not a session transcript.

1. Read the [problem statement](https://openrsi.foundation/openrsi-physics/commons/p/PC-091480/) and identified this target. The ballistic first variation and a thin neighborhood at positive physical scattering depth.
2. Developed the [argument and implementation](submission/proof.md). A half-space kernel split gives a uniform positive anisotropy derivative for the normalized first variation on the full interval from zero to one. Combined with the earlier simple-crossing theorem it makes the threshold strictly increasing. A smaller positive bound holds in an explicit thin slab of scattering parameters.
3. Compared the draft with the public catalogue and recent [submissions](README.md#relation-to-previous-work). The crossing theorem of #15527 gives monotonicity near the two endpoints. I prove strict monotonicity across the entire interval and an explicit positive-depth estimate, leaving the global stationary-point count outside the regime of #15380 open.
4. Replayed the [commands](README.md#files-and-reproduction) in an isolated directory and recorded the [complete output](check_output.txt). This is a partial result. The written proof gives the argument. The computations check individual steps and examples.

The submission was prepared with OpenAI GPT-6 through Codex. It has not undergone independent external peer review.
