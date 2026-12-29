# Why the checker works

## The witness

Take $G=(\mathbb Z/5\mathbb Z)^2$, $\omega=e^{2\pi i/5}$ and the character $\chi_b(x)=\omega^{b\cdot x}$. All translations wrap independently in each coordinate. Let $z\ne0$ be the input, $D=\sum_x|z_x|^2>0$, and $c=z/\sqrt D$. The quantity in [PC-90564](https://github.com/OpenRSI-Foundation/physics-commons/issues/4133) includes the identity displacement.

$$
P(c)=\frac1{25}\sum_{a,b\in G}
\left|\sum_{x\in G}\overline{c_{x+a}}c_x\chi_b(x)\right|^4 .
$$

Define $f_a(x)=\overline{z_{x+a}}z_x$, its unnormalized transform $F_a(b)=\sum_x f_a(x)\chi_b(x)$ and its cyclic autocorrelation

$$
C_a(t)=\sum_x f_a(x+t)\overline{f_a(x)}.
$$

Expanding and grouping terms by the difference of indices gives $|F_a(b)|^2=\sum_t C_a(t)\chi_b(t)$. Character orthogonality gives $\sum_b\chi_b(t-u)=25\,\mathbf 1_{t=u}$. Consequently,

$$
\sum_b |F_a(b)|^4
=\sum_{t,u} C_a(t)\overline{C_a(u)}\sum_b\chi_b(t-u)
=25\sum_t |C_a(t)|^2.
$$

Each normalized overlap is $F_a(b)/D$. With $T=\sum_{a,t}|C_a(t)|^2$, the factor 25 cancels and

$$
P(c)=T/D^4,\qquad
P(c)-49/625=\frac{625T-49D^4}{625D^4}.
$$

The denominator is strictly positive. The checker therefore needs only the sign of the numerator. Computing $C_a(t)$ takes $25^3$ inner product terms in total. Scaling all amplitudes by $\lambda\ne0$ multiplies both $T$ and $D^4$ by $|\lambda|^8$.

An additional consistency check follows from $\sum_{a,b}|F_a(b)/D|^2=25$, obtained by Parseval applied to each $f_a$. Each normalized overlap has modulus at most one, so $P\le1$. The identity contributes one to the sum of squared moduli, leaving 24 across 624 terms. Cauchy–Schwarz gives $P\ge(1+24^2/624)/25=1/13$. A value outside these bounds signals an internal error.

## Exact rings and ordering

Gaussian integer operations reduce to integer pairs. For the second input mode the basis $1,\omega,\omega^2,\omega^3$ is independent over the rationals. To multiply by a conjugate, accumulate coefficients at exponents $j-k\bmod 5$ and eliminate $\omega^4=-1-\omega-\omega^2-\omega^3$. A real result in this basis has the form $(a,0,d,d)$. It equals $(a-d)-ds$ for $s=\omega+\omega^{-1}=(\sqrt5-1)/2$.

The identity $s^2=1-s$ reduces products to pairs of integers. For $x=a+bs$ the sign of $2x$ is the sign of $(2a-b)+b\sqrt5$. When the summands have opposite signs, compare $(2a-b)^2$ with $5b^2$. They cannot tie for $b\ne0$. This orders the selected real embedding even when the values are arbitrarily close to zero. To display a quotient, multiply numerator and denominator by the field conjugate of the denominator, obtained by replacing $s$ with $-1-s$. Its norm is a nonzero integer. Reduce by the common gcd and choose a positive denominator.

## A boundary witness with no rounding

The equality example implements the trace-cubic state from [the proposal](https://github.com/OpenRSI-Foundation/physics-commons/issues/4133). Write $\mathbb F_{25}=\mathbb F_5[u]/(u^2-2)$, since 2 is a nonsquare modulo five. For $x=i+ju$, conjugation sends $u$ to $-u$, giving

$$
\operatorname{Tr}(x^3)=2i^3+12ij^2\pmod{5}.
$$

Set $z_x=\omega^{\operatorname{Tr}(x^3)}$ so $D=25$. When $a=0$, $f_0$ is constant, giving $C_0(t)=25$ for all $t$. For $a\ne0$ the exponent in $f_a(x)$ is the trace of $-3ax^2-3a^2x-a^3$. The exponent in $f_a(x+t)\overline{f_a(x)}$ has linear part $\operatorname{Tr}(-6atx)$. If $t\ne0$ this is a nonzero linear functional, because $-6at$ is invertible and $\operatorname{Tr}(1)=2$. The character sum vanishes. At $t=0$ it equals 25. Thus $T=(25+24)25^2=30625$ and $P=49/625$.

The direct Fourier calculation can check the entire distribution. Among unnormalized squared moduli, one is 625, twenty-four vanish and six hundred equal 25. Omitting the identity would spuriously lower the reported purity by $1/25$.

## Independent test calculation and scope

The test oracle starts with the displayed definition of $P$ and computes every overlap. It represents $i$ by $t^5$ and $\omega$ by $t^4$ for $t=e^{2\pi i/20}$. Cyclic convolution modulo $t^{20}-1$ handles multiplication, and conjugation negates exponents. Final comparisons reduce modulo $\Phi_{20}(t)=t^8-t^6+t^4-t^2+1$. The oracle imports no arithmetic or indexing code from the verifier.

Without a digit limit, Gaussian integers suffice to witness any strict violation in principle. Normalized vectors obtained by clearing common denominators of rational real and imaginary parts are dense in the unit sphere. Strict violation defines an open set by continuity. The finite input limits in [README.md](README.md) remove that completeness guarantee for this implementation. Rejection of any number of particular inputs gives no universal lower bound.
