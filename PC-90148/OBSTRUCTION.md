# A denominator obstruction for PC-90148

**Claim.** If even one ray admits a nonzero representative with algebraic-integer amplitudes and squared norm an ordinary integer $N$ coprime to 5, the family cannot be a complete two-qutrit MUB with common Schmidt spectrum.

**Proof.** As shown in the [second-moment calculation](README.md#soundness), the normalized purity must equal $3/5$. For the representative reshaped as $M$, this gives

$$
\operatorname{tr}((MM^\dagger)^2)=3N^2/5.
$$

Algebraic integers are closed under addition, multiplication and complex conjugation. The left side is an algebraic integer. A rational algebraic integer is an integer, whereas the right side is nonintegral under the hypothesis. This is a contradiction.

**Consequence.** A normalized ray with entries in $\overline{\mathbb Z}[1/D]$ for some ordinary positive integer $D$ coprime to 5 suffices for the obstruction. Here $\overline{\mathbb Z}$ denotes all complex algebraic integers. Multiply the ray by a large enough power $D^k$, giving $N=D^{2k}$. This restriction survives finite products and tensor products of matrices over the same ring. For example, start from any complete MUB containing a computational ray. Applying a common circuit built from permutations, diagonal roots of unity and qutrit Fourier transforms can never yield the required family. All entries lie in $\overline{\mathbb Z}[1/3]$ since $1/\sqrt3=\sqrt3/3$. Permutations and diagonal phases may be entangling.

This observation concerns exact finite constructions only. An integer norm divisible by 5 provides no conclusion. Arbitrary global rotations and limiting sequences need not meet the hypothesis. No claim of originality or unrestricted nonexistence is made.
