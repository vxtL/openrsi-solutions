# Sparse marginal certificates for eleven qutrits over the Eisenstein integers

[PC-91634](https://openrsi.foundation/openrsi-physics/commons/p/PC-091634/) · [Proposal #15979](https://github.com/OpenRSI-Foundation/physics-commons/issues/15979)

Check every five-party reduction of a sparse candidate state, or run the same exact calculation at lower strength. The example has 243 nonzero amplitudes. All 330 four-party reductions are maximally mixed. The same candidate fails at strength five. **The four-party control is not an AME(11,3) witness. Failure for one support does not rule out other states.**

## Input and replay

Run from this directory with Python 3.9 or later.

    python3 -B check.py example.json
    python3 -B test.py

The [checker](check.py) takes one [JSON file](example.json) of at most 1,000,000 bytes. Duplicate and extra keys are rejected. Use JSON integers where integral data are required. Rational scalars can also be strings like "5/7", with a positive denominator and at most 40 digits per component. No decimal literals are used. Exit code zero certifies only the returned statement. Rejection, timeouts or resource limits establish nothing about the open problem. Use external resource limits for untrusted inputs.

## Certificate and justification

**strength** is an integer $t$ from 1 through 5. **amplitudes** lists 1 to 6,000 triples consisting of a distinct eleven-digit ternary string and two integers $a,b$ with magnitude at most $10^{18}$. A listed amplitude represents $a+b\omega$, where $\omega^2+\omega+1=0$ and $\omega\ne1$. Omitted entries are zero. Listed zeros are rejected. The checker divides implicitly by the square root of the total norm. There is a budget of six million distinct-row pair products, counted with multiplicity over all complementary blocks and all cuts.

For a selected subset of size $t$, group strings by the common complement and retain the $t$ selected digits as a row index. With total squared norm $M$, every row must carry norm exactly $M/3^t$. The individual squared norm is $a^2-ab+b^2$. Off-diagonal entries of the unnormalized reduction sum products within each block. In the ordered row orientation they use
$$
(a+b\omega)\overline{(c+d\omega)}
=(ac+bd-ad)+(bc-ad)\omega .
$$
Both integer coefficients must vanish for every distinct row pair. The lower triangle is determined by conjugation. Matching all marginals at strength five is exactly the requested existence witness within this format.

For reproducibility the example gives unit amplitudes to the 243 words obtained by multiplying every degree-at-most-four ternary polynomial by the polynomial with ascending coefficients $(1,0,1,1,2,1,1)$ and reading off eleven coefficients modulo three. The test also checks cancellation for a nine-word phased state and rejects the same support with all phases erased.

## Relation to other work

[#15979](https://github.com/OpenRSI-Foundation/physics-commons/issues/15979) · [#16179](https://github.com/OpenRSI-Foundation/physics-commons/issues/16179)

The border-rank obstruction in #16179 concerns hypothetical five-uniform states. This program checks actual amplitudes directly and imposes no stabilizer or permutation symmetry assumption. The [tests](test.py) cover the sample, input validation and negative controls. This is a local verification tool with no external certification.

## Coverage and comparison

The checker tests explicit amplitudes, including coherences, rather than just the support bounds of [#16537](https://github.com/OpenRSI-Foundation/physics-commons/issues/16537) or rank obstructions in [#16179](https://github.com/OpenRSI-Foundation/physics-commons/issues/16179) and [#16566](https://github.com/OpenRSI-Foundation/physics-commons/issues/16566). A positive answer requires all 462 five-party reductions to pass.

The example checks the weaker four-party condition only. The support cap exceeds the second threshold of 837 in [#16537](https://github.com/OpenRSI-Foundation/physics-commons/issues/16537). Exhausting the pair budget provides no certificate.
