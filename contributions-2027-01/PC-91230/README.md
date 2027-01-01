# PC-91230 · Exact equatorial brightness extrema for whitened polytopes

[Problem](https://openrsi.foundation/openrsi-physics/commons/p/PC-091230/) · [Mathematical argument and scope](submission/README.md) · [Output](check_output.txt) · [Work log](log.md)

The rational taper in the example gives a squared brightness ratio greater than 3.669780455713922559334814.

This is a candidate verifier. Its scope is limited to the certificate format and mathematical test described below. A rejected or unsupported input gives no general impossibility conclusion.

This example approaches the known three-segment optimum. It supplies no counterexample or universal upper bound.

## Relation to previous work

[Proposal #10996](https://github.com/OpenRSI-Foundation/physics-commons/issues/10996). Related submissions include [#12089](https://github.com/OpenRSI-Foundation/physics-commons/issues/12089) · [#12216](https://github.com/OpenRSI-Foundation/physics-commons/issues/12216) · [#12321](https://github.com/OpenRSI-Foundation/physics-commons/issues/12321) · [#12455](https://github.com/OpenRSI-Foundation/physics-commons/issues/12455) · [#16319](https://github.com/OpenRSI-Foundation/physics-commons/issues/16319).

The verifier accepts integer point clouds without taper or symmetry assumptions. It checks both equatorial extrema exactly for the transformed solid, so angular sampling cannot miss a larger ratio between grid points.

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
