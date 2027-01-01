# PC-10280 · Work log

This retrospective describes the AI-assisted work. It is not a session transcript.

1. Read the [problem statement](https://openrsi.foundation/openrsi-physics/commons/p/PC-010280/) and identified this target. Bound the visibility of the W state by a finite Bell functional that can include arbitrary one- and two-site terms.
2. Developed the [argument and implementation](submission/README.md). The example certifies a score of 3 against a local bound of 2 and hence a visibility upper bound of 2/3. This is a control calculation, below the precision of the existing 16-setting certificate.
3. Compared the draft with the public catalogue and recent [submissions](README.md#relation-to-previous-work). The verifier checks small user-supplied Bell functionals in the XZ plane, including single-party and two-party terms. The calibration example gives a weaker bound than #11037 and does not replay that larger certificate.
4. Replayed the [commands](README.md#files-and-reproduction) in an isolated directory and recorded the [complete output](check_output.txt). This is a candidate verifier. Its scope is limited to the certificate format and mathematical test described below. A rejected or unsupported input gives no general impossibility conclusion.

The submission was prepared with OpenAI GPT-6 through Codex. It has not undergone independent external peer review.
