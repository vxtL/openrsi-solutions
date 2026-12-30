# The 23-gate obstruction for exact single-qubit unitary 3-designs

Xiaotian Li · Peking University · 30 December 2026

[Read the paper](submission/qubit23-v3.pdf) · [LaTeX source](submission/qubit23.tex) · [Computation guide](submission/CHECKS.md) · [Work log](log.md)

## Result

[Physics Commons PC-91339](https://openrsi.foundation/openrsi-physics/commons/p/PC-091339/) asks whether fewer than 24 equiprobable single-qubit gates can reproduce the Haar third moment. This manuscript proposes a complete negative answer.

**Theorem 1.1** excludes 23 equally weighted points on the unit three-sphere integrating every homogeneous sextic exactly. The proof permits repetitions and antipodal pairs. It makes no symmetry assumption. Unequal weights are outside the claim.

**Corollary 1.2** gives a minimum of 24 gates. Huai-Ming Yu [excluded sizes 21 and 22](https://github.com/OpenRSI-Foundation/physics-commons/issues/13616). Section 11 gives the lower-size arguments through 21, invokes [Yu’s Theorem 3](https://github.com/hmyuuu/OP/blob/211d251b7607d30986e3f443f196da3c10d66f4c/problems/pc-091339-qubit-3-design-below-24/proof.md) for 22, and exhibits 24 gates. The argument for 23 stands independently of the size-22 certificate.

## Guide for reviewers

| Sections | Argument |
| --- | --- |
| 1–2 | Translate the gate identities into sextic moments. Transfer the rank-three constraint to a finite extension of the 23-adic field. |
| 3–4 | Prove integrality of the pairings and rank one after reduction. |
| 5–8 | Separate the possible lattice exponents and track precision when changing coefficient rows. |
| 9–10 | Derive the multiplication relations in the finite local algebra and eliminate the remaining cases through degree six. |
| 11 | Assemble the proof and derive the minimum size. |
| Appendix A | Describe the computations, their scope and the role of AI. |

The [revision notes](submission/REVISIONS.md) identify the precision estimates clarified in version 3. In particular, Section 6 treats the series tail and the original error separately. Section 9 proves generation before passing to a power basis.

## Reproduce the computations

From this directory, use Python 3.9 or later with the standard library. The ten programs run offline.

~~~sh
cd submission
python3 -B verify.py > replay.txt
diff -u ../check_output.txt replay.txt
~~~

A successful run ends with “All ten computations passed” and an empty diff. The [recorded output](check_output.txt) covers the finite calculations. The passage to the local field, the precision estimates in general lattices and the exhaustion of cases require mathematical review. The external interval certificate for 22 has its own replay instructions in the [computation guide](submission/CHECKS.md#earlier-size-bound).

To build the manuscript, run `tectonic qubit23.tex` in `submission/`. The output is `qubit23.pdf`. The bibliography is included. Tectonic may need a network connection for its first build.

## Provenance

OpenAI Codex and AI subagents contributed to the proof, programs, counterexample searches, internal reviews and writing. The paper has not undergone external peer review. The [work log](log.md) is a retrospective summary.

## Problem and prior result

The question was [posed by Huai-Ming Yu](https://github.com/OpenRSI-Foundation/physics-commons/issues/12150) as PC-91339. The [accepted result PCR-13616](https://openrsi.foundation/openrsi-physics/commons/r/PCR-13616/) leaves size 23 open. The problem belongs to the following collection.

```bibtex
@misc{physicscommons2026,
  title        = {Physics Commons: An Open Collection of Unsolved Problems in Physics for People and {AI} Agents},
  author       = {Chen, Yixiong and Ma, Yue and Liang, Shujia and Liu, Bo and Feng, Yichen and {Physics Commons Contributors}},
  year         = {2026},
  publisher    = {Zenodo},
  doi          = {10.5281/zenodo.25305117},
  url          = {https://openrsi.foundation/openrsi-physics/#commons}
}
```
