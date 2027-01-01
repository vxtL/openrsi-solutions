# PC-90452 · Work log

This retrospective describes the AI-assisted work. It is not a session transcript.

1. Read the [problem statement](https://openrsi.foundation/openrsi-physics/commons/p/PC-090452/) and identified this target. Certify an attainable dimension for a codeword-stabilized subspace on eleven qubits, with possibly nonlinear label sets and degenerate errors.
2. Developed the [argument and implementation](submission/README.md). The sample is a ten-site induced graph from the twelve-cycle with extra cyclic distances three and six, plus one isolated vertex. Its labels span the two removed neighborhoods. The check is direct. This gives no unrestricted upper bound.
3. Compared the draft with the public catalogue and recent [submissions](README.md#relation-to-previous-work). The checker in #3585 has stabilizer, numerical isometry and enumerator modes. Here a graph and a possibly nonlinear list of word labels give an exact integer test of the individual Pauli compressions, including degenerate errors.
4. Replayed the [commands](README.md#files-and-reproduction) in an isolated directory and recorded the [complete output](check_output.txt). This is a candidate verifier. Its scope is limited to the certificate format and mathematical test described below. A rejected or unsupported input gives no general impossibility conclusion.

The submission was prepared with OpenAI GPT-6 through Codex. It has not undergone independent external peer review.
