# PC-91474 · Rigorous peak counts from separated sample values

[Problem](https://openrsi.foundation/openrsi-physics/commons/p/PC-091474/) · [Mathematical argument and scope](submission/README.md) · [Output](check_output.txt) · [Work log](log.md)

The example certifies at least two peaks for two spectral lines. The checker flags a counterexample if the bound exceeds the number of lines.

This is a candidate verifier. Its scope is limited to the certificate format and mathematical test described below. A rejected or unsupported input gives no general impossibility conclusion.

Neither a global upper bound nor a counterexample follows from the example.

## Relation to previous work

[Proposal #14348](https://github.com/OpenRSI-Foundation/physics-commons/issues/14348). Related submissions include [#15470](https://github.com/OpenRSI-Foundation/physics-commons/issues/15470) · [#15622](https://github.com/OpenRSI-Foundation/physics-commons/issues/15622) · [#15723](https://github.com/OpenRSI-Foundation/physics-commons/issues/15723) · [#17617](https://github.com/OpenRSI-Foundation/physics-commons/issues/17617).

The proposal verifies specific two- and three-line examples. This checker handles user-supplied rational spectra of up to 16 lines, certifying strict peaks by an elementary exponential series with a rational tail bound.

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
