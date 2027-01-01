# PC-91375 · Exact rank-two obstructions to pure-state identification

[Problem](https://openrsi.foundation/openrsi-physics/commons/p/PC-091375/) · [Mathematical argument and scope](submission/README.md) · [Output](check_output.txt) · [Work log](log.md)

An integer matrix identity certifies an omitted Hermitian rank-two combination without diagonalization. The tests include a set of 248 measured strings.

This is a candidate verifier. Its scope is limited to the certificate format and mathematical test described below. A rejected or unsupported input gives no general impossibility conclusion.

Rejection of a witness leaves injectivity open. This test alone cannot determine the minimum count.

## Relation to previous work

[Proposal #13510](https://github.com/OpenRSI-Foundation/physics-commons/issues/13510). Related submissions include [#13710](https://github.com/OpenRSI-Foundation/physics-commons/issues/13710) · [#16539](https://github.com/OpenRSI-Foundation/physics-commons/issues/16539).

The proposal tests missed commuting groups and positive identifiability certificates. Here an arbitrary integer combination of omitted strings can certify noninjectivity directly, even with noncommuting terms. The tests include a 240-observable case of that type.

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
