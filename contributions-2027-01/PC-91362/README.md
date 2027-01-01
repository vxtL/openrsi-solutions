# PC-91362 · A ramification obstruction to algebraic MUB-balanced rays in prime dimension

[Problem](https://openrsi.foundation/openrsi-physics/commons/p/PC-091362/) · [Mathematical argument and scope](submission/proof.md) · [Output](check_output.txt) · [Work log](log.md)

For prime $p\equiv1\pmod4$, if a balanced ray has algebraic coordinate ratios, their field must have some prime above $p$ whose ramification index is divisible by $p-1$. Separate normalization of the two Fourier factors avoids assuming complex conjugation fixes the chosen place.

This is a partial result. The written proof gives the argument. The computations check individual steps and examples.

The result excludes low-degree fields and fields unramified at $p$. It does not exclude highly ramified candidates.

## Relation to previous work

[Proposal #13227](https://github.com/OpenRSI-Foundation/physics-commons/issues/13227). Related submissions include [#14578](https://github.com/OpenRSI-Foundation/physics-commons/issues/14578) · [#16504](https://github.com/OpenRSI-Foundation/physics-commons/issues/16504).

The previous exclusion in #14578 is for dimension five. Here a necessary ramification condition applies in every prime dimension congruent to one modulo four, under the algebraic-ratio hypothesis.

## Files and reproduction

[check.py](submission/check.py)

Tested with Python 3.12. Run from this directory with assertions enabled unless the command explicitly uses optimization. The output file includes the expected exit codes.

```sh
cd submission
python3 -B check.py
```

Xiaotian Li, Peking University (vxtL). OpenAI GPT-6 via Codex assisted with the derivation, implementation, testing and editing. The problem and prior contributions are credited above and in the linked argument. The text and data contributed here are available under CC BY 4.0 and the contributed code under Apache-2.0. Third-party sources retain their own terms.
