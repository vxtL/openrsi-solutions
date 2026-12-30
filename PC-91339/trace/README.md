# PC-91339 research trajectory

This supplement to [Physics Commons #15266](https://github.com/OpenRSI-Foundation/physics-commons/issues/15266) records the search for an obstruction to a 23-gate equal-weight qubit 3-design. The [V3 manuscript and verification files](https://github.com/vxtL/openrsi-solutions/tree/61378289e50682049c301e8a2ca42fb5d42a9d79/PC-91339) remain at their original commit. Some intermediate claims in this record were subsequently corrected.

## Reading the record

[session.jsonl](session.jsonl) contains 5,235 timestamped events from the main research thread and 103 subagent threads. Download the raw file if GitHub omits the preview. Each UTF-8 line is one event. The line number equals its `seq`. Use `agent` to follow one thread and `call_id` to join a tool call to its output. Parallel work is interleaved. All times are UTC on 30 December 2026.

| Lines | What to look for |
| --- | --- |
| 1–18 | Opening research plan, literature search and first calculations |
| 363–371 | An interval check stops with an unresolved box |
| 3707–3814 | Local conditions at small primes, the 23-adic approach and the reduction to isolated solutions |
| 3829–4102 | Work on ramification, including the (2, 4, 6) case and contact equations |
| 4274–4320 | First candidate proof, followed by a gap in the error estimate |
| 4425–4555 | Local counterexamples and revisions following the valuation and geometry audits |
| 4600–4667 | Manuscript preparation and direct resultants of degrees 110 and 150 |
| 4879–4894 | First manuscript reports and the pivot correction |
| 5117–5175 | Second review and the V3 changes |
| 5208–5228 | Final source checks |
| 5232–5235 | Verification in a clean directory, all ten checks and the 40 rendered pages |

## Scope and verification

The events were extracted from the original Codex records. Timestamps come from those records. The export includes 385 research messages and 2,425 tool calls with their results. Some messages are in Chinese. References to drafts, review decisions and local publication plans describe the state of work at the time.

The [manifest](manifest.json) lists the source aliases, hashes, event counts and omissions. It marks `complete` as `false`. The export excludes personal conversations, unrelated activity, private context and duplicated fork histories. Long results may be excerpted. Search results retain selected links or status information. Local paths and runtime identifiers have been masked. Some commands depend on earlier session state. Use the verification files in the V3 release for reproduction.

With the [Physics Commons checker](https://openrsi.foundation/openrsi-physics/trace/pc_trace.py) saved as `pc_trace.py` beside the downloaded `trace` directory, run

```sh
python3 pc_trace.py check trace
python3 -c "import hashlib,json,pathlib; p=pathlib.Path('trace'); assert hashlib.sha256((p/'session.jsonl').read_bytes()).hexdigest()==json.loads((p/'manifest.json').read_text())['session_sha256']"
```

The [format guide](https://openrsi.foundation/openrsi-physics/trace/TRACE_FORMAT.md) describes the event fields. These checks verify formatting and file integrity. The mathematical argument is in the V3 manuscript.
