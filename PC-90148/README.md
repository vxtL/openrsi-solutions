# PC-90148 · Exact verification of a two-qutrit MUB witness

Local work for [problem #1804](https://github.com/OpenRSI-Foundation/physics-commons/issues/1804). This program can certify an explicit **yes** witness in a bounded algebraic format. The example is a deliberate near miss. Existence remains unresolved here. The accompanying [arithmetic observation](OBSTRUCTION.md) excludes a restricted class of constructions.

## Reproduce

From this directory, use Python 3.9 or newer with its standard library.

```sh
python3 -I -B example.py
python3 -I -B test_verify.py
python3 -I -B verify.py nine_equal.json
```

The first command regenerates the fixture. The last should exit **1** with

```text
REJECT within=360 cross=3645 spectra=90 purity!=3/5: 90 first=[0] det!=det[0]: 0 first=[]
```

See [observed results](check_output.txt), including optimized mode. To check a proposed witness replace the last filename. Require both exit 0 and an ACCEPT line. Exit 1 identifies a failed mathematical condition on these rays only. Exit 2 covers input, I/O and representation errors. Treat any interruption or other outcome as inconclusive. For untrusted files apply external CPU and memory limits.

## Certificate

Supply one UTF-8 JSON object. Its four required keys are listed below. Duplicate and extra keys, floats, nonfinite numbers and booleans are disallowed. Maximum size is 2,000,000 bytes. Each integer has at most 30 decimal digits.

* `format` equals `"pc90148-v1"`.
* `polynomial` gives all coefficients of a monic integer polynomial $p$ of degree $1\le d\le 12$, constant first.
* `interval` gives two endpoints $a<b$ as pairs of integers [numerator, positive denominator]. Require $p(a)p(b)<0$ and a rational interval Horner evaluation of $p'$ on $[a,b]$ excluding zero. Narrow the interval if this sufficient test fails. Write $t$ for the unique real root there.
* `bases` has shape [10 bases][9 columns][9 amplitudes]. Entry $3x+y$ of each column uses $|x\rangle_A|y\rangle_B$ throughout. Each nonzero column represents its ray. Zero amplitudes are allowed. An amplitude is an integer or a pair [real part, imaginary part]. Each part is an integer or a coefficient list of length 1 through $d$ in increasing powers of $t$.

For instance, with `polynomial=[-3,0,1]` and `interval=[[1,1],[2,1]]`, the amplitude `[-1,[0,1]]` means $-1+i\sqrt 3$. A real $t$ is `[[0,1],0]`, whereas `[0,1]` means $i$. The complete [example input](nine_equal.json) uses this field. Clear rational denominators separately in each column. The verifier accepts no supplied scores, spectra, norm claims or arithmetic code.

The input represents rays over $\mathbb Q(t,i)$ subject to the caps. A finite set of algebraic complex amplitudes has real and imaginary parts in one real number field. By the primitive element theorem one can choose a generator, scale it to an algebraic integer and clear denominators per column. The resulting minimal polynomial admits a sufficiently narrow rational interval with the derivative test. The caps can exclude such representations. Numerical approximations and general impossibility proofs are outside scope.

## Soundness

Multiplication reduces the integer polynomial modulo $p$. For a remainder $r$, zero at $t$ is decided by whether $\gcd_{\mathbb Q[X]}(r,p)$ changes sign between the endpoints, with constants and zero handled directly. The gcd divides $p$, whose unique root in the interval is simple. This works even if $p$ is reducible. No division in a quotient ring is needed.

For each nonzero column $v_i$, let $N_i=v_i^\dagger v_i>0$. The represented unit vector is $v_i/\sqrt{N_i}$. The program checks all $10\binom92=360$ within-basis orthogonalities and all $\binom{10}2 9^2=3645$ cross-basis identities $9|v_i^\dagger v_j|^2=N_iN_j$. A failed pair terminates the check early.

For a complete MUB let $P_i$ be the 90 normalized projectors. The positive operator $S=\sum_i P_i^{\otimes 2}$ is supported on the 45-dimensional symmetric subspace. It has trace 90 and squared Hilbert–Schmidt norm $\operatorname{tr}(S^2)=90+10\cdot9\cdot81/81=180$. Equality in Cauchy–Schwarz on that subspace gives $S=2\Pi_{\rm sym}=I+F_A F_B$, with $F_A,F_B$ the swaps of the respective subsystems. Contracting with $F_A$ gives the sum of reduced purities $27+27=54$. Identical spectra therefore force each purity to be $3/5$.

Reshape each $v_i$ as $M_i$ and set $R_i=M_iM_i^\dagger$, $q_i=\operatorname{tr}(R_i^2)$, $d_i=|\det M_i|^2$. For all 90 states the program checks

$$
5q_i=3N_i^2,\qquad d_i N_0^3=d_0 N_i^3 .
$$

The characteristic polynomial of $R_i/N_i$ is then $X^3-X^2+X/5-d_0/N_0^3$. This verifies the spectrum including multiplicities, even with zero eigenvalues. On this input domain every valid witness satisfies every test and acceptance implies a witness to the original question.

## Why this fixture is difficult

In $\mathbb F_3$, label the nine noncomputational bases by $(a,b)$ and columns by $(m,n)$. With $\omega=e^{2\pi i/3}$ the entries before normalization are

$$
2\omega^{a(x^2-y^2)+bxy+mx+ny+x^2y}.
$$

Within a basis the inner products reduce to character sums. Across distinct pairs the cubic cancels. The Hessian of the remaining quadratic has determinant $-4(\Delta a)^2-(\Delta b)^2\ne0$ in $\mathbb F_3$. Taking the squared modulus of the character sum and grouping by shifts kills each nonzero shift by character orthogonality. The zero shift contributes 9, giving the required modulus 3 before the factor of 2 per column. Constant modulus handles the tenth, computational basis.

Removing local row and column phases leaves $\omega^{(x^2+bx)y}$ up to scale. Two rows coincide and the third is orthogonal to them because $x^2+bx$ takes one value twice and another once. All **81** such rays have spectrum $(2/3,1/3,0)$. The remaining nine have $(1,0,0)$. Every determinant agrees, yet all purities miss $3/5$.

The tests independently check every pair via Eisenstein integers and each spectrum via minors. They also test the converse pitfall. Matrices $\mathrm{diag}(1+\sqrt5,2,0)$ and $\mathrm{diag}(\sqrt{3+\sqrt{10}},1,1)$ have the exact target purity after normalization but distinct determinants. These exercise the spectral stage separately. No end-to-end positive witness is known to us. See [work log and sources](log.md).
