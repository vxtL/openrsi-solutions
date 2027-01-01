# PC-91594 · A linear stability estimate for near-optimal stellar brightness maps

[Problem](https://openrsi.foundation/openrsi-physics/commons/p/PC-091594/) · [Mathematical argument and scope](submission/proof.md) · [Output](check_output.txt) · [Work log](log.md)

For all feasible pairs of brightness maps, a single integrable weight bounds their weighted disagreement linearly by the sum of their amplitude deficits. Its essential support contains an entire visible limb within the belt. The grid and area lemmas of #15995 also give an unweighted linear estimate on a fixed set exceeding three quarters of the belt.

This is a partial result. The written proof gives the argument. The computations check individual steps and examples.

Measurable slack sets may have empty interior. Global uniqueness remains open.

## Relation to previous work

[Proposal #15676](https://github.com/OpenRSI-Foundation/physics-commons/issues/15676). Related submissions include [#15995](https://github.com/OpenRSI-Foundation/physics-commons/issues/15995) · [#16019](https://github.com/OpenRSI-Foundation/physics-commons/issues/16019).

The exceptional-area bounds in #15995 and #16019 concern exact maximizers. Here one fixed weight controls disagreement of every feasible pair linearly by their amplitude deficits, with an unweighted estimate on a fixed set larger than three quarters of the belt.

## Files and reproduction

[area.md](submission/area.md) · [test.py](submission/test.py)

Tested with Python 3.12. Run from this directory with assertions enabled unless the command explicitly uses optimization. The output file includes the expected exit codes.

```sh
cd submission
python3 -B test.py
```

Xiaotian Li, Peking University (vxtL). OpenAI GPT-6 via Codex assisted with the derivation, implementation, testing and editing. The problem and prior contributions are credited above and in the linked argument. The text and data contributed here are available under CC BY 4.0 and the contributed code under Apache-2.0. Third-party sources retain their own terms.
