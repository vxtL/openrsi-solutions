# PC-91534 · Work log

This retrospective describes the AI-assisted work. It is not a session transcript.

1. Read the [problem statement](https://openrsi.foundation/openrsi-physics/commons/p/PC-091534/) and identified this target. The per-observable relative moment estimate for a deterministic family of boundary decoders, with arbitrary joint positive tests on their outputs and a large reference register.
2. Developed the [argument and implementation](submission/proof.md). On $n=L-2$ sites of a prescribed row of $A$, retain $r\le n/(8\max(k,3))$ decoded qubits whose nonidentity logical Paulis all have weight at least $n/4$. The desired exponential relative estimate holds for every such decoder and every joint positive operator on these registers from copies two through $k$ and the untouched sites from copy one. These decoders exist at linear rate and the argument works at every positive depth.
3. Compared the draft with the public catalogue and recent [submissions](README.md#relation-to-previous-work). The column-support results in #16027 and #16707 allow a different class of tests. My per-test argument permits high-weight decoded outputs spanning the full width, coupled to the remaining sites of the first copy, at every fixed positive depth.
4. Replayed the [commands](README.md#files-and-reproduction) in an isolated directory and recorded the [complete output](check_output.txt). This is a partial result. The written proof gives the argument. The computations check individual steps and examples.

The submission was prepared with OpenAI GPT-6 through Codex. It has not undergone independent external peer review.
