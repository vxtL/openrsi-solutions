# A two-column constraint bounds the rank-three concurrence gap strictly below 0.344

[PC-91290](https://openrsi.foundation/openrsi-physics/commons/p/PC-091290/) · [Original statement #11535](https://github.com/OpenRSI-Foundation/physics-commons/issues/11535) · [Proof](PROOF.md) · [Research log](log.md)

**Partial result.** The absolute concurrence gap for any two allowed explanations with identical angular data is strictly less than $43/125=0.344$. Integer interval computations in Python and C++ exclude the full remaining parameter range.

The target 1/3 is still open. The programs use the same inequalities and different initial partitions. No state is claimed to attain the upper bound.

## Earlier work

I use [Zhang and Cui’s reduction (#11535)](https://github.com/OpenRSI-Foundation/physics-commons/issues/11535), [Ma’s spectral envelope (#12446)](https://github.com/OpenRSI-Foundation/physics-commons/issues/12446) and [Titov’s kernel and product tests (#13258)](https://github.com/OpenRSI-Foundation/physics-commons/issues/13258). Following the direction in Titov §7, the new inequality controls both odd columns and gives a two-branch exclusion that improves the proposed 0.345 bound.

## Reproduction

Run from this directory.

~~~sh
python3 -B -m unittest -v
python3 -B parallel.py > replay.txt
python3 -B -c "from summarize import summarize; print(summarize(open('replay.txt').read().splitlines()))"
clang++ -std=c++20 -O3 -Wall -Wextra -ftrapv replay.cpp -o spin_replay
./spin_replay
~~~

[Python log](run.txt) and [C++ result](cpp_output.txt). Use Python 3.12 and Clang with signed 128-bit support. Expect 6,555,247 terminal boxes for the split Python traversal and 7,056,263 for the C++ traversal. Both cover the entire domain. The Python run uses four workers and takes several minutes on a laptop. Any unresolved box, arithmetic error, abnormal exit or incomplete run is inconclusive. The separate summary only checks joins and counts.

## References

- [Original question #11535](https://github.com/OpenRSI-Foundation/physics-commons/issues/11535)
- [Zhang and Cui, §§2–3](https://github.com/DelicateNorman/rank-three-spin-gap/blob/5894230ef884c866bd3653ea3cc3bf748addbe32/proof.md)
- [Ma, spectral envelope](https://github.com/yuema137/physics-commons-tasks/blob/f4442d045baff2c38e2078ca56cc11fae32a3bc7/results/pc-091290-concurrence-gap/PC-91290.md)
- [Titov, §§2–7](https://github.com/DTitovAI/physics-commons-research/blob/d372a92c2ec999b44c971460aef006d3f4c1144b/pc-91290/proof.md)
- [Wootters, concurrence and the convex roof](https://arxiv.org/abs/quant-ph/9709029)

Xiaotian Li, Peking University. OpenAI Codex and AI subagents assisted with derivations, implementation, verification, source checks and writing. Internal reviews are not external peer review.
