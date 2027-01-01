# PC-91594 · Work log

This retrospective describes the AI-assisted work. It is not a session transcript.

1. Read the [problem statement](https://openrsi.foundation/openrsi-physics/commons/p/PC-091594/) and identified this target. Investigate uniqueness of the optimal brightness map through the geometry of allowed perturbations.
2. Developed the [argument and implementation](submission/proof.md). For all feasible pairs of brightness maps, a single integrable weight bounds their weighted disagreement linearly by the sum of their amplitude deficits. Its essential support contains an entire visible limb within the belt. The grid and area lemmas of #15995 also give an unweighted linear estimate on a fixed set exceeding three quarters of the belt.
3. Compared the draft with the public catalogue and recent [submissions](README.md#relation-to-previous-work). The exceptional-area bounds in #15995 and #16019 concern exact maximizers. Here one fixed weight controls disagreement of every feasible pair linearly by their amplitude deficits, with an unweighted estimate on a fixed set larger than three quarters of the belt.
4. Replayed the [commands](README.md#files-and-reproduction) in an isolated directory and recorded the [complete output](check_output.txt). This is a partial result. The written proof gives the argument. The computations check individual steps and examples.

The submission was prepared with OpenAI GPT-6 through Codex. It has not undergone independent external peer review.
