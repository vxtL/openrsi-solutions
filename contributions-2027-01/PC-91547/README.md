# PC-91547 · Uniform large-time comparison at every threshold for periodic trapping

[Problem](https://openrsi.foundation/openrsi-physics/commons/p/PC-091547/) · [Mathematical argument and scope](submission/proof.md) · [Output](check_output.txt) · [Work log](log.md)

For each fixed period, beyond a time depending only on that period, strict comparison holds simultaneously for all positive integer thresholds and every positive nonconstant sample with mean one. This includes thresholds growing proportionally to time, even if the smallest holding mean tends to zero. The argument also treats short times and small contrast.

This is a partial result. The written proof gives the argument. The computations check individual steps and examples.

The remaining regime is finite time away from the two extremes at contrast outside the proven neighborhood.

## Relation to previous work

[Proposal #15648](https://github.com/OpenRSI-Foundation/physics-commons/issues/15648). Related submissions include [#15795](https://github.com/OpenRSI-Foundation/physics-commons/issues/15795) · [#15937](https://github.com/OpenRSI-Foundation/physics-commons/issues/15937) · [#16643](https://github.com/OpenRSI-Foundation/physics-commons/issues/16643).

The near-uniform result is known from #15795. The additional large-time cutoff here depends only on the period and applies to every threshold at once, including thresholds beyond the central range and samples with arbitrarily small holding means.

## Files and reproduction

[check_bloch.py](submission/check_bloch.py) · [verify_coefficients.py](submission/verify_coefficients.py)

Tested with Python 3.12, NumPy 2.3.5. Run from this directory with assertions enabled unless the command explicitly uses optimization. The output file includes the expected exit codes.

```sh
cd submission
python3 -B verify_coefficients.py
python3 -B check_bloch.py
```

Xiaotian Li, Peking University (vxtL). OpenAI GPT-6 via Codex assisted with the derivation, implementation, testing and editing. The problem and prior contributions are credited above and in the linked argument. The text and data contributed here are available under CC BY 4.0 and the contributed code under Apache-2.0. Third-party sources retain their own terms.
