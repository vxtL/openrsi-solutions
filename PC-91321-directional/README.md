# A directional crossing theorem gives a polynomial visibility bound for disconnected mirrors

[PC-91321](https://openrsi.foundation/openrsi-physics/commons/p/PC-091321/) · [Original statement #12151](https://github.com/OpenRSI-Foundation/physics-commons/issues/12151) · [Proof](PROOF.md) · [Research log](log.md)

**Partial result.** For each unit normal $n$, the incoming measure of rays whose velocity changes sign along $n$ is at least four times the largest component width along $n^\perp$. For area $\pi$ and at most $m$ components this yields $F\ge 6/(\pi^2 m^{3/2})$ and, for $m\ge3$, $F\ge(3/2)\sqrt m\,\sin^2(1/m)$. For at most two components $F>0.47529$.

The unrestricted infimum remains open. The hull condition in §5 is used only in the separate low-overlap estimate. The main bound has no hull condition.

## Earlier work

My earlier [#13407](https://github.com/OpenRSI-Foundation/physics-commons/issues/13407) proved a count-dependent bound with a loss from recursive splitting. The new crossing argument works directly with the full scattering map, including interactions between components with overlapping convex hulls.

## Reproduction

Run from this directory.

~~~sh
python3 -B check.py
~~~

[Expected output](check_output.txt). Python 3.9 or newer, standard library. The script integrates a disk benchmark, checks sample tangents and verifies the two-component constant using fractions. The geometric argument in §§1–3 requires mathematical review.

## References

- [Original question #12151](https://github.com/OpenRSI-Foundation/physics-commons/issues/12151)
- [Earlier submission #13407](https://github.com/OpenRSI-Foundation/physics-commons/issues/13407)
- [Previous proof, fixed version](https://github.com/vxtL/openrsi-solutions/blob/2d9d8d42cdef6dad4e220a4850d4fd1551bb56ac/PC-91321/PROOF.md)
- [Plakhov and Roshchina, §1.2](https://arxiv.org/pdf/2401.08928v2#page=3)
- [Plakhov, §§2.1–2.2](https://arxiv.org/pdf/math/0607129#page=5)
- [Karasev, Petrunin and Plakhov, pp. 2–3](https://arxiv.org/pdf/2606.10608v2#page=3)

Xiaotian Li, Peking University. OpenAI Codex and AI subagents assisted with derivations, implementation, verification, source checks and writing. Internal reviews are not external peer review.
