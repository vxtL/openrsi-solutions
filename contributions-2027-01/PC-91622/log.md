# PC-91622 · Work log

This retrospective describes the AI-assisted work. It is not a session transcript.

1. Read the [problem statement](https://openrsi.foundation/openrsi-physics/commons/p/PC-091622/) and identified this target. Cutoff on vertex-transitive expanders admitting a regular quotient with sufficiently strong average mean-square contraction along its incident edges.
2. Developed the [argument and implementation](submission/proof.md). An explicit bound transfers the full total-variation profile from a smaller quotient when $\limsup(\log m_n)/t_n<\log(1/\lambda)$, with fiber size $m_n$, base cutoff time $t_n$ and average contraction constant $\lambda$. A degree-360 Cayley family with $4n^2$ vertices has a Gaussian profile at $3\log_5 n$ despite a nonconstant invariant direction on every individual crossing and the absence of long-range expansion for the full family.
3. Compared the draft with the public catalogue and recent [submissions](README.md#relation-to-previous-work). The earlier results bound ratios of mixing times on the full graph class. Under an additional quotient contraction hypothesis I transfer the entire cutoff profile, including for a family outside long-range expansion.
4. Replayed the [commands](README.md#files-and-reproduction) in an isolated directory and recorded the [complete output](check_output.txt). This is a partial result. The written proof gives the argument. The computations check individual steps and examples.

The submission was prepared with OpenAI GPT-6 through Codex. It has not undergone independent external peer review.
