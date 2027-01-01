# PC-91570 · Exact worst-case acceptance for real interferometers with a uniform input shuffle

[Problem](https://openrsi.foundation/openrsi-physics/commons/p/PC-091570/) · [Mathematical argument and scope](submission/README.md) · [Output](check_output.txt) · [Work log](log.md)

The five-port example has sector acceptance probabilities 1/4, 2/5, 0 and 2/5, with worst case 2/5.

This is a candidate verifier. Its scope is limited to the certificate format and mathematical test described below. A rejected or unsupported input gives no general impossibility conclusion.

The program optimizes the adversarial input for the given test. It supplies no asymptotic lower bound or improvement over the known test.

## Relation to previous work

[Proposal #15732](https://github.com/OpenRSI-Foundation/physics-commons/issues/15732). Related submissions include [#15831](https://github.com/OpenRSI-Foundation/physics-commons/issues/15831) · [#16458](https://github.com/OpenRSI-Foundation/physics-commons/issues/16458) · [#16749](https://github.com/OpenRSI-Foundation/physics-commons/issues/16749) · [#17097](https://github.com/OpenRSI-Foundation/physics-commons/issues/17097).

The earlier calculation in #15732 assumes a common column norm. This implementation permits distinct column norms and checks the worst nonsymmetric sector after taking a rational mixture of input-shuffled networks.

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
