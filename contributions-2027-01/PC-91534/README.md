# PC-91534 · Relative Scrooge moment bounds for prescribed high-weight decoded observables

[Problem](https://openrsi.foundation/openrsi-physics/commons/p/PC-091534/) · [Mathematical argument and scope](submission/proof.md) · [Output](check_output.txt) · [Work log](log.md)

On $n=L-2$ sites of a prescribed row of $A$, retain $r\le n/(8\max(k,3))$ decoded qubits whose nonidentity logical Paulis all have weight at least $n/4$. The desired exponential relative estimate holds for every such decoder and every joint positive operator on these registers from copies two through $k$ and the untouched sites from copy one. These decoders exist at linear rate and the argument works at every positive depth.

This is a partial result. The written proof gives the argument. The computations check individual steps and examples.

The argument uses only output-gate Haar invariance and the common mean. Unrestricted observables on all copies remain open.

## Relation to previous work

[Proposal #15312](https://github.com/OpenRSI-Foundation/physics-commons/issues/15312). Related submissions include [#16027](https://github.com/OpenRSI-Foundation/physics-commons/issues/16027) · [#16525](https://github.com/OpenRSI-Foundation/physics-commons/issues/16525) · [#16707](https://github.com/OpenRSI-Foundation/physics-commons/issues/16707).

The column-support results in #16027 and #16707 allow a different class of tests. My per-test argument permits high-weight decoded outputs spanning the full width, coupled to the remaining sites of the first copy, at every fixed positive depth.

## Files and reproduction

[test.py](submission/test.py)

Tested with Python 3.12. Run from this directory with assertions enabled unless the command explicitly uses optimization. The output file includes the expected exit codes.

```sh
cd submission
python3 -B test.py
```

Xiaotian Li, Peking University (vxtL). OpenAI GPT-6 via Codex assisted with the derivation, implementation, testing and editing. The problem and prior contributions are credited above and in the linked argument. The text and data contributed here are available under CC BY 4.0 and the contributed code under Apache-2.0. Third-party sources retain their own terms.
