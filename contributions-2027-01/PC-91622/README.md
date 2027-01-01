# PC-91622 · Cutoff profile transfer through average contraction over quotient edges

[Problem](https://openrsi.foundation/openrsi-physics/commons/p/PC-091622/) · [Mathematical argument and scope](submission/proof.md) · [Output](check_output.txt) · [Work log](log.md)

An explicit bound transfers the full total-variation profile from a smaller quotient when $\limsup(\log m_n)/t_n<\log(1/\lambda)$, with fiber size $m_n$, base cutoff time $t_n$ and average contraction constant $\lambda$. A degree-360 Cayley family with $4n^2$ vertices has a Gaussian profile at $3\log_5 n$ despite a nonconstant invariant direction on every individual crossing and the absence of long-range expansion for the full family.

This is a partial result. The written proof gives the argument. The computations check individual steps and examples.

This treats a subclass of the transitive expanders in the question. A general graph need not admit the required quotient.

## Relation to previous work

[Proposal #15880](https://github.com/OpenRSI-Foundation/physics-commons/issues/15880). Related submissions include [#16070](https://github.com/OpenRSI-Foundation/physics-commons/issues/16070) · [#16229](https://github.com/OpenRSI-Foundation/physics-commons/issues/16229) · [#16528](https://github.com/OpenRSI-Foundation/physics-commons/issues/16528).

The earlier results bound ratios of mixing times on the full graph class. Under an additional quotient contraction hypothesis I transfer the entire cutoff profile, including for a family outside long-range expansion.

## Files and reproduction

[test.py](submission/test.py)

Tested with Python 3.12. Run from this directory with assertions enabled unless the command explicitly uses optimization. The output file includes the expected exit codes.

```sh
cd submission
python3 -B test.py
```

Xiaotian Li, Peking University (vxtL). OpenAI GPT-6 via Codex assisted with the derivation, implementation, testing and editing. The problem and prior contributions are credited above and in the linked argument. The text and data contributed here are available under CC BY 4.0 and the contributed code under Apache-2.0. Third-party sources retain their own terms.
