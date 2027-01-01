# PC-91535 · Connectivity covariance certificates through a partition recursion

[Problem](https://openrsi.foundation/openrsi-physics/commons/p/PC-091535/) · [Mathematical argument and scope](submission/README.md) · [Output](check_output.txt) · [Work log](log.md)

On the weighted complete bipartite graph K₃,₆ in the sample, the events that 0 connects to 1 and that 2 connects to 3 have strictly positive covariance for every cluster weight strictly between zero and one.

This is a candidate verifier. Its scope is limited to the certificate format and mathematical test described below. A rejected or unsupported input gives no general impossibility conclusion.

The all-parameter coefficient test is sufficient and may be inconclusive. Only a negative certificate would refute the conjecture.

## Relation to previous work

[Proposal #15307](https://github.com/OpenRSI-Foundation/physics-commons/issues/15307). Related submissions include [#15564](https://github.com/OpenRSI-Foundation/physics-commons/issues/15564) · [#15930](https://github.com/OpenRSI-Foundation/physics-commons/issues/15930) · [#17202](https://github.com/OpenRSI-Foundation/physics-commons/issues/17202).

The partition recursion certifies the sign for fixed rational activities across the entire open interval of cluster weights. The sample has rank 8, nullity 10 and 18 edges, beyond the block cutoffs in #15564 and outside the small-activity regime of #15930.

## Files and reproduction

[check.py](submission/check.py) · [example.json](submission/example.json) · [test.py](submission/test.py)

Tested with Python 3.12. Run from this directory with assertions enabled unless the command explicitly uses optimization. The output file includes the expected exit codes.

```sh
cd submission
python3 -B check.py example.json
python3 -B test.py
python3 -B -O test.py
```

Xiaotian Li, Peking University (vxtL). OpenAI GPT-6 via Codex assisted with the derivation, implementation, testing and editing. The problem and prior contributions are credited above and in the linked argument. The text and data contributed here are available under CC BY 4.0 and the contributed code under Apache-2.0. Third-party sources retain their own terms.
