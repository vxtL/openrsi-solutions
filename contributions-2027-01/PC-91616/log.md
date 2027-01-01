# PC-91616 · Work log

This retrospective describes the AI-assisted work. It is not a session transcript.

1. Read the [problem statement](https://openrsi.foundation/openrsi-physics/commons/p/PC-091616/) and identified this target. The Aldous–Caputo gap equality for arbitrary positive rates when the sets omitted by updates are nested or disjoint pairwise.
2. Developed the [argument and implementation](submission/proof.md). In this class the collective and tagged gaps agree. Decompose functions of unordered label sets into subset harmonics and map their normalized vectors to tensors of centered one-site indicators on smaller universes. The shuffle projections are dominated there by first-factor tagged projections. The orthogonal complement reduces to chains of commuting projections.
3. Compared the draft with the public catalogue and recent [submissions](README.md#relation-to-previous-work). Theorem 2 of the [special-cases proof](https://github.com/estirner/caputo-special-cases/blob/301326ac2723a9a46c6c2c117519559ecfbe9e71/PROOF.md) handles pairwise disjoint omitted sets. I extend this to arbitrarily nested laminar families and give a nested example failing both #16081 and #16228.
4. Replayed the [commands](README.md#files-and-reproduction) in an isolated directory and recorded the [complete output](check_output.txt). This is a partial result. The written proof gives the argument. The computations check individual steps and examples.

The submission was prepared with OpenAI GPT-6 through Codex. It has not undergone independent external peer review.
