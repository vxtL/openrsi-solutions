# PC-13637 · Infinite-lag realizability from a finite hidden process

[Problem](https://openrsi.foundation/openrsi-physics/commons/p/PC-013637/) · [Mathematical argument and scope](submission/README.md) · [Output](check_output.txt) · [Work log](log.md)

The control emits 1 on the adjacent bit pattern 10 in an independent fair bit stream, with α=0 and density 1/4. This is a realizability witness only, below the known record.

This is a candidate verifier. Its scope is limited to the certificate format and mathematical test described below. A rejected or unsupported input gives no general impossibility conclusion.



## Relation to previous work

Related submissions include [#6461](https://github.com/OpenRSI-Foundation/physics-commons/issues/6461) · [#10153](https://github.com/OpenRSI-Foundation/physics-commons/issues/10153) · [#10670](https://github.com/OpenRSI-Foundation/physics-commons/issues/10670).

For a submitted finite hidden Markov process the checker tests all separation constraints by a finite recurrence, including every lag beyond the nearest neighbor. This verifies individual lower-bound witnesses, with no improvement claimed over #10670.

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
