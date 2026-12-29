# Research summary for PC-91290

29 December 2026. This is a retrospective work log, not a full session trajectory.

We started from the rank-three determinant identity, the power-ratio reduction and Titov's kernel test. We corrected an index ordering in an exploratory one-column calculation and used the two-column norm instead. A search of the earlier solutions found Ma's equivalent spectral envelope, and Titov had already proposed coupling the remaining rows. The note credits both.

An exploratory threshold of 0.3435 was not certified. We fixed the threshold at 0.344, checked both branches of the transverse constraint, replayed the interval exclusions in two languages and tested endpoint signs, rounding and the spectral formulas separately. The two programs share the analytic reduction. The proof does not require adopting the earlier numerical upper bounds.

Python 3.12 standard library, SymPy for auxiliary algebra, and Clang C++20 with checked signed 128-bit arithmetic. OpenAI Codex (GPT-6) and separate AI subagents performed the research and internal review. Source checks included the Physics Commons catalogue, GitHub issues and the documents cited in [the reading list](README.md#references). No exhaustive priority claim is made.
