# PC-91329 · Work log

This retrospective describes the AI-assisted work. It is not a session transcript.

1. Read the [problem statement](https://openrsi.foundation/openrsi-physics/commons/p/PC-091329/) and identified this target. Ruling out proposed six-setting designs, including full boxes of continuously perturbed real axes. The ambiguous states are allowed to depend on the axes.
2. Developed the [argument and implementation](submission/README.md). The exact checker certifies 16 distinct continuous families of orthogonal pure-state pairs for each design in an explicit 54-coordinate box. Each family is parametrized by an interval, and every pair gives identical probabilities in all six settings. At the integer center, all 45 squared cosines of same-site angles are distinct. All 90 ordered four-degree tests of #14079 are inconclusive there, as confirmed by separate integer arithmetic.
3. Compared the draft with the public catalogue and recent [submissions](README.md#relation-to-previous-work). The box certificate works for independently perturbed axes with no orbit assumption. At its center, all 90 four-degree tests in the comparison with #14079 are inconclusive, yet the contraction test certifies 16 disjoint families.
4. Replayed the [commands](README.md#files-and-reproduction) in an isolated directory and recorded the [complete output](check_output.txt). This is a candidate verifier. Its scope is limited to the certificate format and mathematical test described below. A rejected or unsupported input gives no general impossibility conclusion.

The submission was prepared with OpenAI GPT-6 through Codex. It has not undergone independent external peer review.

[Original preparation notes](submission/log.md)
