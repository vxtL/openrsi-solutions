# PC-91634 · Sparse marginal certificates for eleven qutrits over the Eisenstein integers

[Problem](https://openrsi.foundation/openrsi-physics/commons/p/PC-091634/) · [Mathematical argument and scope](submission/README.md) · [Output](check_output.txt) · [Work log](log.md)

The example has 243 nonzero amplitudes. All 330 four-party reductions are maximally mixed. The same candidate fails at strength five.

This is a candidate verifier. Its scope is limited to the certificate format and mathematical test described below. A rejected or unsupported input gives no general impossibility conclusion.

The four-party control is not an AME(11,3) witness. Failure for one support does not rule out other states.

## Relation to previous work

[Proposal #15979](https://github.com/OpenRSI-Foundation/physics-commons/issues/15979). Related submissions include [#16179](https://github.com/OpenRSI-Foundation/physics-commons/issues/16179) · [#16452](https://github.com/OpenRSI-Foundation/physics-commons/issues/16452) · [#16537](https://github.com/OpenRSI-Foundation/physics-commons/issues/16537) · [#16566](https://github.com/OpenRSI-Foundation/physics-commons/issues/16566).

The checker tests explicit amplitudes, including coherences, rather than just the support bounds of #16537 or rank obstructions in #16179 and #16566. A positive answer requires all 462 five-party reductions to pass.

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
