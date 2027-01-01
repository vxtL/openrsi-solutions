# PC-91270 · Six global measurement bases for all three two-qubit marginals

[Problem](https://openrsi.foundation/openrsi-physics/commons/p/PC-091270/) · [Mathematical argument and scope](submission/README.md) · [Output](check_output.txt) · [Work log](log.md)

Real integer coordinates of Hermitian projectors allow an exact rank comparison with all 36 one-site and two-site Pauli targets. The bases may be entangled and unrelated.

This is a candidate verifier. Its scope is limited to the certificate format and mathematical test described below. A rejected or unsupported input gives no general impossibility conclusion.

No sufficient six-basis example is supplied.

## Relation to previous work

[Proposal #11397](https://github.com/OpenRSI-Foundation/physics-commons/issues/11397). Related submissions include [#12292](https://github.com/OpenRSI-Foundation/physics-commons/issues/12292) · [#12351](https://github.com/OpenRSI-Foundation/physics-commons/issues/12351) · [#12525](https://github.com/OpenRSI-Foundation/physics-commons/issues/12525) · [#13489](https://github.com/OpenRSI-Foundation/physics-commons/issues/13489).

The restricted impossibility theorems and the necessary transition-matrix test do not decide sufficiency of a supplied six-tuple. This verifier tests all 36 target operators by exact rank on Gaussian-rational rays, including entangled bases.

## Files and reproduction

[check.py](submission/check.py) · [test_local.py](submission/test_local.py)

Tested with Python 3.12. Run from this directory with assertions enabled unless the command explicitly uses optimization. The output file includes the expected exit codes.

```sh
cd submission
python3 -B -m unittest -q
python3 -B -I check.py negative.json  # expected rejection, exit 1
```

Xiaotian Li, Peking University (vxtL). OpenAI GPT-6 via Codex assisted with the derivation, implementation, testing and editing. The problem and prior contributions are credited above and in the linked argument. The text and data contributed here are available under CC BY 4.0 and the contributed code under Apache-2.0. Third-party sources retain their own terms.
