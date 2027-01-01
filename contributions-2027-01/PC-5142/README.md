# PC-5142 · Exact twentieth-root transition certificates

[Problem](https://openrsi.foundation/openrsi-physics/commons/p/PC-005142/) · [Mathematical argument and scope](submission/README.md) · [Output](check_output.txt) · [Work log](log.md)

The sample is a product triple. Acceptance of three bases does not imply extendibility, and this phase alphabet need not contain an optimal family.

This is a candidate verifier. Its scope is limited to the certificate format and mathematical test described below. A rejected or unsupported input gives no general impossibility conclusion.



## Relation to previous work

Related submissions include [#3423](https://github.com/OpenRSI-Foundation/physics-commons/issues/3423) · [#6976](https://github.com/OpenRSI-Foundation/physics-commons/issues/6976) · [#7646](https://github.com/OpenRSI-Foundation/physics-commons/issues/7646) · [#11325](https://github.com/OpenRSI-Foundation/physics-commons/issues/11325) · [#15561](https://github.com/OpenRSI-Foundation/physics-commons/issues/15561).

This is a construction test for a whole family of flat bases. It checks all pairwise transition magnitudes exactly without requiring membership in the specific families studied in #11325 or #15561.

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
