# PC-91581 · Work log

This retrospective describes the AI-assisted work. It is not a session transcript.

1. Read the [problem statement](https://openrsi.foundation/openrsi-physics/commons/p/PC-091581/) and identified this target. Check a stabilizer code and an admissible iid Pauli law for violation of the logical collision inequality.
2. Developed the [argument and implementation](submission/README.md). The five-qubit example has sixteen populated syndromes and collision probability 1295/3968. A separate enumeration reproduces the fraction.
3. Compared the draft with the public catalogue and recent [submissions](README.md#relation-to-previous-work). The input checks may use mixed axes outside the one-axis result of #15852 and the special two-check families of #17421. The checker evaluates an individual code at a specified admissible rational law, including atypical cases not determined by #17011.
4. Replayed the [commands](README.md#files-and-reproduction) in an isolated directory and recorded the [complete output](check_output.txt). This is a candidate verifier. Its scope is limited to the certificate format and mathematical test described below. A rejected or unsupported input gives no general impossibility conclusion.

The submission was prepared with OpenAI GPT-6 through Codex. It has not undergone independent external peer review.
