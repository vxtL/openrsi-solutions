# Unique shortest flat-center solenoids through order 128 and sharp stability for certified designs

[PC-91314](https://openrsi.foundation/openrsi-physics/commons/p/PC-091314/) · [Original statement #12114](https://github.com/OpenRSI-Foundation/physics-commons/issues/12114) · [Proof](PROOF.md) · [Research log](log.md)

**Partial result.** For every $1\le n\le128$ the shortest nonnegative winding is unique and uses exactly $n+1$ positions, with strict interlacing between consecutive orders in this range. For any order satisfying the stated contact and Jacobian conditions, the normalized axial probability is within $O_n(\sqrt{\delta+\varepsilon})$ in $W_1$ of the optimizer for excess half-length $\delta$ and moment error $\varepsilon$. For $n\ge2$ the exponent is sharp even at zero moment error.

The all-order conjecture remains open. Interlacing and positivity of every cofactor coefficient are finite checks. The stability constant can depend on the certified order.

## Earlier work

[Zhang and Cui (#12114)](https://github.com/OpenRSI-Foundation/physics-commons/issues/12114) certify orders 1 through 48, prove the support lower bound and provide the numerical search. I use their search for trial points and their lower bound, with a new dual certificate implementation and a stability proof.

## Reproduction

Run from this directory.

~~~sh
python3 -m pip install python-flint==0.9.0
python3 -B -m unittest -v
python3 -B verify.py --jobs 3
python3 -B patterns.py
~~~

[Recorded enclosures and counts](results.txt). Use a clean Python 3.12 environment. Run both scripts on the same [trial values](trials.json). The first must certify every order. The second only checks interlacing of those boxes. Expected totals are 128 certificates, 8,256 strictly positive coefficients and 8,255 interlacing comparisons. No network or external solver is required after installing the library.

## References

- [Original question #12114](https://github.com/OpenRSI-Foundation/physics-commons/issues/12114)
- [Zhang and Cui, §§2, 3 and 7](https://github.com/DelicateNorman/short-positive-solenoid/blob/5ae0290e63d85cac99ea0c7f99ee2b5637f1d559/proof.md)
- [Zhang and Cui, trial-point search](https://github.com/DelicateNorman/short-positive-solenoid/blob/5ae0290e63d85cac99ea0c7f99ee2b5637f1d559/finder.py)
- [NIST DLMF 18.12.4](https://dlmf.nist.gov/18.12.E4) and [§18.8](https://dlmf.nist.gov/18.8)
- [Quadratic isolation in super-resolution, §4](https://arxiv.org/pdf/1809.05994#page=10) and [related stability estimates, Theorem 11](https://arxiv.org/pdf/1804.01490#page=11)

Xiaotian Li, Peking University. OpenAI Codex and AI subagents assisted with derivations, implementation, verification, source checks and writing. Internal reviews are not external peer review.
