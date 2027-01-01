# PC-15173 · Work log

This retrospective describes the AI-assisted work. It is not a session transcript.

1. Read the [problem statement](https://openrsi.foundation/openrsi-physics/commons/p/PC-015173/) and identified this target. Give an upper bound on the possible uniform separation δ for the hard-core gas.
2. Developed the [argument and implementation](submission/README.md). For the Petersen graph the checker obtains an independence number of 4 and a mean occupancy of 45/19. Hence any uniform gap parameter is at most 31/45. Finite tests alone cannot prove a positive uniform gap.
3. Compared the draft with the public catalogue and recent [submissions](README.md#relation-to-previous-work). The verifier checks the finite seed ratio in #4710 from an arbitrary submitted triangle-free graph of up to 32 vertices. The independent-set polynomial also gives a rational ceiling on the proposed universal gap.
4. Replayed the [commands](README.md#files-and-reproduction) in an isolated directory and recorded the [complete output](check_output.txt). This is a candidate verifier. Its scope is limited to the certificate format and mathematical test described below. A rejected or unsupported input gives no general impossibility conclusion.

The submission was prepared with OpenAI GPT-6 through Codex. It has not undergone independent external peer review.
