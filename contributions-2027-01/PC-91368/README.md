# PC-91368 · Exact complex five-dimensional Kochen–Specker certificates

[Problem](https://openrsi.foundation/openrsi-physics/commons/p/PC-091368/) · [Mathematical argument and scope](submission/README.md) · [Output](check_output.txt) · [Work log](log.md)

The program identifies all orthogonal pairs and bases from exact coordinates. Branching on a required basis and eliminating every orthogonal neighbour enforces both constraints, including pairs outside listed bases.

This is a candidate verifier. Its scope is limited to the certificate format and mathematical test described below. A rejected or unsupported input gives no general impossibility conclusion.

The sample is an existing construction. A smaller uncolourable example would improve its upper bound.

## Relation to previous work

[Proposal #13430](https://github.com/OpenRSI-Foundation/physics-commons/issues/13430). Related submissions include [#14792](https://github.com/OpenRSI-Foundation/physics-commons/issues/14792) · [#14910](https://github.com/OpenRSI-Foundation/physics-commons/issues/14910).

The cited exclusions give lower bounds. This checker addresses the construction side with complex rational coordinates and enforces orthogonal pairs even when no listed basis contains them.

## Files and reproduction

[check.py](submission/check.py) · [reference.json](submission/reference.json) · [test_local.py](submission/test_local.py)

Tested with Python 3.12. Run from this directory with assertions enabled unless the command explicitly uses optimization. The output file includes the expected exit codes.

```sh
cd submission
python3 -B -m unittest -q
python3 -B -I check.py reference.json
```

Xiaotian Li, Peking University (vxtL). OpenAI GPT-6 via Codex assisted with the derivation, implementation, testing and editing. The problem and prior contributions are credited above and in the linked argument. The text and data contributed here are available under CC BY 4.0 and the contributed code under Apache-2.0. Third-party sources retain their own terms.
