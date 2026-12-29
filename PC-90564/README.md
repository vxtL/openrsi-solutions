# PC-90564 · Exact counterexample checker for two five-level systems

[Physics Commons PC-90564](https://openrsi.foundation/openrsi-physics/commons/p/PC-090564/) asks whether every pure state of two five-level systems has stabilizer purity at least $49/625$. This package checks **one proposed violation** from its amplitudes. It makes no claim of a global bound or a new counterexample.

[Derivation](PROOF.md) · [Test output](check_output.txt) · [Work log](log.md)

## Run offline

Use Python 3.9 or later with its standard library. From this directory run the tests and then check a candidate.

```sh
python3 -I -B test_verifier.py
python3 -I -B check.py examples/trace_cubic.json
```

The second command **intentionally exits 1**. The known state attains equality. The checker prints one JSON line on stdout. Only exit 0 together with `STRICT_COUNTEREXAMPLE` certifies a violation. The test suite itself exits 0 on success.

| Exit | Verdict | Interpretation |
|---|---|---|
| 0 | `STRICT_COUNTEREXAMPLE` | This input gives $P<49/625$. |
| 1 | `EQUALITY` | This input gives $P=49/625$. |
| 1 | `ABOVE` | This input gives $P>49/625$. |
| 2 | `INVALID` | The file, syntax or state is invalid. |
| 3 | `OUT_OF_SCOPE` | Unknown format, unsupported ring or resource limit. No decision. |
| 4 | `INTERNAL_ERROR` | An arithmetic invariant failed. No decision. |

The exit codes describe this standalone program. Treat any missing output, unexpected exit or malformed response as inconclusive. For a new result, keep the submitted input file alongside the output so others can recompute it.

## Certificate format

Supply exactly one path to a regular UTF-8 JSON file of at most 16,384 bytes. The top-level object contains exactly three fields. See [a complete Gaussian example](examples/complex.json) and [the equality certificate](examples/trace_cubic.json).

| Field | Required value |
|---|---|
| `schema` | `"pc90564/v1"` |
| `ring` | `"gaussian"` or `"cyclotomic5"` |
| `amplitudes` | Array of 25 coefficient arrays, one per basis state |

Use position $5i+j$ for the basis state $|i\rangle|j\rangle$, starting at zero. Each coefficient must be a JSON integer literal with at most 64 decimal digits excluding its sign. Reject duplicate keys, strings in coefficient slots, booleans, decimals, scientific notation, nonfinite values, extra fields and the all-zero vector. A certificate supplies only amplitudes. There is no score, threshold, normalization factor or tolerance to trust.

* In `gaussian` mode, `[a,b]` denotes $a+bi$ with $i^2=-1$.
* In `cyclotomic5` mode, `[a,b,c,d]` denotes $a+b\omega+c\omega^2+d\omega^3$, where $\omega=e^{2\pi i/5}$. For instance `[-1,-1,-1,-1]` is $\omega^4$.

The checker implicitly normalizes the vector. A common nonzero scale has no effect on the result. Rational real and imaginary parts can be cleared to Gaussian integers using one common denominator, subject to the limits above. There are no restrictions on which entries vanish or on the state's entanglement. The program does not accept arbitrary algebraic or approximate inputs. Clearing denominators and rounding are different operations. A result on rounded data applies only to that rounded state.

## Audit the output

For a valid candidate $z$, write $s=\omega+\omega^{-1}=(\sqrt5-1)/2$. The fields `D`, `T`, `D4` and `gap_numerator` each encode a real number $a+bs$ as two decimal integer **strings** `[a,b]`. The strings preserve large integers in JSON readers with limited numeric precision. The field `purity` is a triple `[p,q,r]` representing $(p+qs)/r$ in lowest terms with $r>0$.

* `D` is the squared norm of the input, `D4` is $D^4$, and `T` is the sum of squared cyclic autocorrelations defined in [the derivation](PROOF.md).
* The normalized purity is $T/D^4$. The sign of `gap_numerator`, equal to $625T-49D^4$, determines the verdict.
* `counterexample` is a boolean for valid inputs. Errors and unsupported inputs have a `reason` and no score.

| File under `examples/` | Expected verdict | Check |
|---|---|---|
| [basis.json](examples/basis.json) | `ABOVE` | $P=1$ |
| [complex.json](examples/complex.json) | `ABOVE` | $P=42905709/352275361$ |
| [irrational.json](examples/irrational.json) | `ABOVE` | $D=26+s$, with nonrational purity |
| [trace_cubic.json](examples/trace_cubic.json) | `EQUALITY` | $D=25,\ T=30625,\ D^4=390625$ |
| [invalid_forged.json](examples/invalid_forged.json) | `INVALID` | Extra fields claim a false result |
| [invalid_zero.json](examples/invalid_zero.json) | `INVALID` | Zero vector |
| [unsupported.json](examples/unsupported.json) | `OUT_OF_SCOPE` | One 65-digit coefficient |

## Validation and limits

[check.py](check.py) uses integer autocorrelations on $(\mathbb Z/5)^2$. [fourier_oracle.py](fourier_oracle.py) is a separate test implementation of the original 625-term Fourier sum using a twentieth root of unity. The oracle reads only trusted test fixtures. [test_verifier.py](test_verifier.py) compares both calculations, including a state less than $10^{-95}$ above equality and a nonrational scaling of the exact equality state. It also tests malformed and forged inputs, resource limits, the CLI, and signs near algebraic cancellation.

No genuine below-threshold state is supplied. The suite exercises the accepting arithmetic branch with **synthetic totals** bracketing equality. These totals have no input channel in the CLI. The suite can also run under `python3 -I -B -O test_verifier.py`. A passed suite establishes reproducibility of the listed checks only.

## Sources and provenance

* Qingyun Qian, [Physics Commons proposal #4133](https://github.com/OpenRSI-Foundation/physics-commons/issues/4133), 2026. The original post specifies the Pauli convention, Gaussian-integer witness idea, Parseval bound and trace-cubic calibration.
* M. Knipfer, A. Roman, K. Matcheva and K. T. Matchev, [Analytical Landscape of Maximal Magic for Two-Qutrit States and Beyond](https://arxiv.org/abs/2607.07197), 2026. The five-level conjecture motivates the target.
* Related restricted-family results include the [cubic stability neighborhood](https://github.com/OpenRSI-Foundation/physics-commons/issues/4852), [independent cubic rows](https://github.com/OpenRSI-Foundation/physics-commons/issues/5109) and [two row directions](https://github.com/OpenRSI-Foundation/physics-commons/issues/9628). See also [the five-row submission](https://github.com/OpenRSI-Foundation/physics-commons/issues/12379). These studies concern restricted families or neighborhoods. Here the input is a single proposed state with no row or neighborhood promise, subject to the stated encoding limits.
* As an external check, we used the Gaussian-integer centre from [Magicalliuning, fixed revision](https://gist.github.com/Magicalliuning/089f787bbf469242c21fe7c9223f5723/6456ff86a6cdd7687c588469a8df4e2707c6443a). Taking the first 25 integers in the raw array in exact.ts as real parts and the last 25 as imaginary parts gives the squared norm and raw purity numerator in verification.txt exactly, with verdict ABOVE. Exchanging the two coordinates gives the same result. The cited work evaluates a specific state. This package accepts user-supplied amplitudes. No third-party code or example data is bundled.

OpenAI Codex (GPT-6) prepared the derivation, implementation, examples, tests and documentation with access to the proposal, public contribution records and a preliminary local Gaussian-integer calculation. Codex and subagents executed tests and reviewed the mathematics and related work. The two algorithms provide a computational cross-check within the same AI-assisted workflow. No independent human audit or official acceptance is claimed.
