# Exact rank-two obstructions to pure-state identification

[PC-91375](https://openrsi.foundation/openrsi-physics/commons/p/PC-091375/) · [Proposal #13510](https://github.com/OpenRSI-Foundation/physics-commons/issues/13510) · [#13710](https://github.com/OpenRSI-Foundation/physics-commons/issues/13710)

Rule out a proposed set of four-qubit Pauli observables by exhibiting two indistinguishable pure states. An integer matrix identity certifies an omitted Hermitian rank-two combination without diagonalization. The tests include a set of 248 measured strings. **Rejection of a witness leaves injectivity open. This test alone cannot determine the minimum count.**

## Run

Use Python 3.11 or newer with the standard library in this directory.

    python3 -B check.py example.json
    python3 -B test.py

The [checker](check.py) reads one [JSON file](example.json) up to 1,000,000 bytes. A certified result prints one JSON object and exits with status 0. Failure, an inconclusive test or an exceeded bound supplies no certificate. Unknown top-level fields and duplicate keys are rejected. Use JSON integers for counts and integer coordinates. Rationals can be integers or quoted fractions such as "3/7" with a positive denominator. Avoid floating-point literals. Integer magnitudes are capped at $10^{60}$, fraction components at 60 digits. For untrusted inputs apply separate time and memory limits. This is a local witness checker.

## Certificate and argument

Supply *observed* as distinct length-four strings on I,X,Y,Z including IIII. The *witness* object maps omitted strings to signed integer coefficients. Common denominators may be cleared. Pauli strings are in tensor order and $Y_{01}=-i$.

Let $H$ be their Hermitian linear combination. It has trace zero because the identity is measured. Its real action $R$ on real and imaginary parts duplicates every eigenvalue twice. Test $T=\operatorname{tr}(R^2)>0$ and
$$
4R^3=TR .
$$
Every nonzero eigenvalue then has square $T/4$, so exactly four real eigenvalues counted with multiplicity are nonzero. Hence $H$ has rank two with opposite eigenvalues. The associated orthogonal pure states have identical measured averages by Pauli orthogonality. Conversely every nonzero traceless rank-two Hermitian matrix passes the identity. The integer search space is a restriction on witnesses, so lack of such a combination does not certify injectivity.

## Checks

The tests also include an omitted set of 16 Pauli strings containing noncommuting pairs, with all 240 remaining strings measured. The omitted combination is $8(|0\rangle\langle v|+|v\rangle\langle0|)$ in decimal basis labels, with $|v\rangle=|15\rangle+2|3\rangle$. Its two nonzero eigenvalues have square 320. Perturbing the XXXX coefficient by one destroys the certificate.

The [regression tests](test.py) include malformed inputs, known controls and rejected changes. The [replay log](../check_output.txt) records the runs. No external grading service is involved.
