# PC-91362 · No MUB-balanced pure state in dimension five

**Partial result.** For the standard six mutually unbiased bases in the [problem](https://openrsi.foundation/openrsi-physics/commons/p/PC-091362/), no pure state in dimension five has the same measurement probabilities up to permutation in every basis. This includes distributions with repeated values or zeros. The question for the other primes congruent to 1 modulo 4, starting at 13, remains open here.

The [proof](submission/PROOF.md) reduces the problem to 24,883,200,000 assignments of labels to measurement outcomes. Symmetries reduce these to 4,147,602 orbits. For each representative the rank-one equations for a density matrix force every squared probability to vanish. The finite-field calculations apply to the coefficients of those equations, so the underlying state may have arbitrary complex entries.

## Reproduce the calculation

Run the following from this directory, keeping assertions enabled. The full run uses Bash, Clang with C++17, and standard system utilities. All inputs are generated locally.

~~~sh
bash check.sh > reproduced.txt
diff -u check_output.txt reproduced.txt
~~~

The [driver](check.sh) compiles into a temporary directory and sends the representatives through a pipe. An empty diff and successful exit reproduce the [recorded results](check_output.txt). The verification on a machine with Apple Clang 21.0.0 took about 34 seconds. Runtime depends on the host.

| Step | Source | Purpose |
|---|---|---|
| Enumeration | [five.cpp](submission/five.cpp) | Generate orbit minima and sum orbit sizes via stabilizers. |
| Rank modulo 41 | [rank41.inc](submission/rank41.inc) | Expand the quadratics with integer arithmetic. |
| [Independent replay](submission/REPLAY.md) | [replay.cpp](submission/replay.cpp) | Count orbits by fixed points, verify every minimum and evaluate the minors modulo 31. |
| Rank modulo 11 | [rank.inc](submission/rank.inc) | Cross-check the same enumerator with a second order of elimination using Clang vector types. |

For standard C++17 without the vector extension, run `PORTABLE_ONLY=1 bash check.sh`. This uses the first three steps. The C++ compiler can be selected via `CXX`. The portable version suffices for the proof.

[Proposal #13227](https://github.com/OpenRSI-Foundation/physics-commons/issues/13227) identifies a decision at one prime as a partial result. Its candidate-state checker tests existence examples. The program here checks nonexistence at one prime. The [work log](log.md) describes the AI-assisted development and the limits of the verification.
