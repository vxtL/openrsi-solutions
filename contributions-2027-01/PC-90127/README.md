# PC-90127 · Strict comparison and equality of Lee–Yang zeros on finite covers

[Problem](https://openrsi.foundation/openrsi-physics/commons/p/PC-090127/) · [Mathematical argument and scope](submission/README.md) · [Output](check_output.txt) · [Work log](log.md)

Spin pairing produces two Chebyshev polynomials. Sturm counts for these and their gcd compare the largest roots exactly, including equality without a supplied separating point. The input may contain both trivial and nontrivial components.

This is a candidate verifier. Its scope is limited to the certificate format and mathematical test described below. A rejected or unsupported input gives no general impossibility conclusion.

No violating cover is claimed.

## Relation to previous work

[Proposal #1709](https://github.com/OpenRSI-Foundation/physics-commons/issues/1709). Related submissions include [#2077](https://github.com/OpenRSI-Foundation/physics-commons/issues/2077) · [#4269](https://github.com/OpenRSI-Foundation/physics-commons/issues/4269) · [#12398](https://github.com/OpenRSI-Foundation/physics-commons/issues/12398) · [#13751](https://github.com/OpenRSI-Foundation/physics-commons/issues/13751).

The original separator test leaves cover triviality unchecked. The new procedure compares the extreme roots without a supplied separator and checks nontriviality, so it can certify equality on a nontrivial cover even at an irrational root.

## Files and reproduction

[check.py](submission/check.py) · [test_local.py](submission/test_local.py)

Tested with Python 3.12. Run from this directory with assertions enabled unless the command explicitly uses optimization. The output file includes the expected exit codes.

```sh
cd submission
python3 -B -m unittest -q
python3 -B -I check.py parallel.json  # expected rejection, exit 1
```

Xiaotian Li, Peking University (vxtL). OpenAI GPT-6 via Codex assisted with the derivation, implementation, testing and editing. The problem and prior contributions are credited above and in the linked argument. The text and data contributed here are available under CC BY 4.0 and the contributed code under Apache-2.0. Third-party sources retain their own terms.
