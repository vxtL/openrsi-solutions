# PC-91521 · Rational collision histories with continuous-time exclusion

[Problem](https://openrsi.foundation/openrsi-physics/commons/p/PC-091521/) · [Mathematical argument and scope](submission/README.md) · [Output](check_output.txt) · [Work log](log.md)

The sample certifies three isolated impacts of three disks, including a repeated pair. All intervening separations are checked on whole time intervals.

This is a candidate verifier. Its scope is limited to the certificate format and mathematical test described below. A rejected or unsupported input gives no general impossibility conclusion.

A finite history cannot settle the exponential bound.

## Relation to previous work

[Proposal #15285](https://github.com/OpenRSI-Foundation/physics-commons/issues/15285). Related submissions include [#16024](https://github.com/OpenRSI-Foundation/physics-commons/issues/16024) · [#17550](https://github.com/OpenRSI-Foundation/physics-commons/issues/17550).

The earlier bounds use geometric restrictions on histories. This verifier certifies finite lower bounds directly by checking all pairs throughout every flight. The tests include a 16-disk history of 120 collisions and a rejected copy missing one event.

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
