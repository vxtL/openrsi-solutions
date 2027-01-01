# PC-91526 · Rational witnesses against the four-qubit spike conjecture

The checker covers the strict-counterexample direction of [PC-91526](https://openrsi.foundation/openrsi-physics/commons/p/PC-091526/). [Earlier work, #15563](https://github.com/OpenRSI-Foundation/physics-commons/issues/15563) proves restricted optimality and controls a neighborhood. This checker evaluates unrestricted Gaussian-integer amplitudes against the exact algebraic threshold. A strict violation, if one exists, persists under some rational approximation by continuity. Finite implementation limits preclude a completeness claim.

Input is one UTF-8 JSON object with only the key `amplitudes`, containing sixteen pairs of integers (real part, imaginary part), ordered by the four-bit computational basis from 0000 to 1111. Use a common scale for every coordinate. Reject the zero vector, duplicate object keys, nonintegers, integers above 128 decimal digits and files exceeding 65,536 bytes. Exit 0 requires a strict violation. Exit 1 means the score does not beat the spike. Exit 2 means a malformed or unsupported input.

## Why this is exact

For a vector $v$ of squared norm $D$, evaluate for each of the 256 masks
$$
 R_{a,b}=\sum_{j=0}^{15}(-1)^{b\cdot j}\overline{v_{j\oplus a}}\,v_j.
$$
This is the Pauli expectation before normalization up to a fourth root of unity. Each mask represents one Pauli string, including the identity. Therefore $F_4=\sum|R_{a,b}|^4/D^4$ is rational.

For the unnormalized spike use $t=c+i\sqrt{1-c^2}$, with $8c^3+4c^2+2c+3=0$. The norm squared is $2+c/2$. When exactly one mask vanishes (30 cases), the unnormalized expectation is $1+c/2$. When both masks are nonzero the two diagonal pieces vanish, and the cross terms have magnitude $|c|/2$ for even overlap (105 cases) or $\sqrt{1-c^2}/2$ for odd overlap (120 cases). Hence
$$
 F_* =1+\frac{30(2+c)^4+105c^4+120(1-c^2)^2}{(4+c)^4}.
$$
To compare, multiply $F_4-F_*$ by $(4+c)^4>0$. Reduce the polynomial modulo the cubic, then compute the determinant of multiplication by the remainder in basis $1,c,c^2$. With $x=2c$ the defining polynomial is $x^3+x^2+x+3$, which has no rational root and positive derivative. It is irreducible with just one real root. The determinant is the value at that real embedding times the squared modulus at either complex embedding. If any embedding is zero, the remainder vanishes identically. Thus the determinant gives the exact sign including equality. There is no root-rounding tolerance.

## Controls

Run `python3 -B -m unittest` to compare with independent dense tensor actions on small integer vectors, to check scaling and phase invariance and to exercise both signs of the exact comparator. Run `python3 -I -B check.py near.json` for a rounded approximation to the spike. This example correctly exits 1, despite matching the benchmark to ordinary display precision. No actual strict counterexample is known here, so there is no positive end-to-end example. Prepared with OpenAI Codex. Independent review pending.
