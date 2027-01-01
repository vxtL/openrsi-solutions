# PC-90138 · A one-variable certificate for the full 2-by-n cross-cut score

[Problem](https://openrsi.foundation/openrsi-physics/commons/p/PC-090138/) · [Mathematical argument and scope](submission/README.md) · [Output](check_output.txt) · [Work log](log.md)

Eliminating the two extreme paired amplitudes reduces the paired envelope to one variable. Exact Bernstein subdivision proves separation from a certified lower bound using all cross-cut spin-flip spectra.

This is a candidate verifier. Its scope is limited to the certificate format and mathematical test described below. A rejected or unsupported input gives no general impossibility conclusion.

No violating pure state is supplied. The reduction specializes the prior general box approach to two qubits on side A.

## Relation to previous work

[Proposal #1730](https://github.com/OpenRSI-Foundation/physics-commons/issues/1730). Related submissions include [#2011](https://github.com/OpenRSI-Foundation/physics-commons/issues/2011) · [#2045](https://github.com/OpenRSI-Foundation/physics-commons/issues/2045) · [#12372](https://github.com/OpenRSI-Foundation/physics-commons/issues/12372).

For two qubits on the smaller side, eliminating both outer amplitudes reduces the paired optimization to polynomial inequalities on one compact interval. This gives a separate Bernstein certificate with all cross-cut contributions retained.

## Files and reproduction

[check.py](submission/check.py) · [test_local.py](submission/test_local.py)

Tested with Python 3.12. Run from this directory with assertions enabled unless the command explicitly uses optimization. The output file includes the expected exit codes.

```sh
cd submission
python3 -B -m unittest -q
python3 -B -I check.py w.json  # expected rejection, exit 1
```

Xiaotian Li, Peking University (vxtL). OpenAI GPT-6 via Codex assisted with the derivation, implementation, testing and editing. The problem and prior contributions are credited above and in the linked argument. The text and data contributed here are available under CC BY 4.0 and the contributed code under Apache-2.0. Third-party sources retain their own terms.
