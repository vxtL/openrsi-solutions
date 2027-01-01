# PC-91387 · Residual certificates for mixed-state list discrimination

[Problem](https://openrsi.foundation/openrsi-physics/commons/p/PC-091387/) · [Mathematical argument and scope](submission/README.md) · [Output](check_output.txt) · [Work log](log.md)

A certificate supplies positive semidefinite approximations to the full and list Gram square roots. Exact residual bounds enclose all off-label errors. The final strict comparison uses the original weights and no floating-point decision.

This is a candidate verifier. Its scope is limited to the certificate format and mathematical test described below. A rejected or unsupported input gives no general impossibility conclusion.

No violating witness is supplied. The optional numerical generator has no role in deciding validity.

## Relation to previous work

[Proposal #13624](https://github.com/OpenRSI-Foundation/physics-commons/issues/13624). Related submissions include [#14616](https://github.com/OpenRSI-Foundation/physics-commons/issues/14616) · [#15466](https://github.com/OpenRSI-Foundation/physics-commons/issues/15466) · [#15705](https://github.com/OpenRSI-Foundation/physics-commons/issues/15705) · [#15730](https://github.com/OpenRSI-Foundation/physics-commons/issues/15730) · [#15790](https://github.com/OpenRSI-Foundation/physics-commons/issues/15790) · [#15802](https://github.com/OpenRSI-Foundation/physics-commons/issues/15802).

The spectral and projection hypotheses of the earlier theorems are unnecessary for this finite witness test. It certifies errors on each list with the original priors, including singular Gram matrices and unequal mixed-state weights.

## Files and reproduction

[check.py](submission/check.py) · [make_roots.py](submission/make_roots.py) · [test_local.py](submission/test_local.py)

Tested with Python 3.12, NumPy 2.3.5. Run from this directory with assertions enabled unless the command explicitly uses optimization. The output file includes the expected exit codes.

```sh
cd submission
python3 -B -m unittest -q
python3 -B -I check.py mixed_certificate.json  # expected rejection, exit 1
```

Xiaotian Li, Peking University (vxtL). OpenAI GPT-6 via Codex assisted with the derivation, implementation, testing and editing. The problem and prior contributions are credited above and in the linked argument. The text and data contributed here are available under CC BY 4.0 and the contributed code under Apache-2.0. Third-party sources retain their own terms.
