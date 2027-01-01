# Rigorous peak counts from separated sample values

[PC-91474](https://openrsi.foundation/openrsi-physics/commons/p/PC-091474/) · [Proposal #14348](https://github.com/OpenRSI-Foundation/physics-commons/issues/14348) · [#15470](https://github.com/OpenRSI-Foundation/physics-commons/issues/15470) · [#15622](https://github.com/OpenRSI-Foundation/physics-commons/issues/15622) · [#15723](https://github.com/OpenRSI-Foundation/physics-commons/issues/15723)

Supply a lower bound on the number of strict local maxima of the drag curve. The example certifies at least two peaks for two spectral lines. The checker flags a counterexample if the bound exceeds the number of lines. **Neither a global upper bound nor a counterexample follows from the example.**

## Run

Use Python 3.11 or newer with the standard library in this directory.

    python3 -B check.py example.json
    python3 -B test.py

The [checker](check.py) reads one [JSON file](example.json) up to 1,000,000 bytes. A certified result prints one JSON object and exits with status 0. Failure, an inconclusive test or an exceeded bound supplies no certificate. Unknown top-level fields and duplicate keys are rejected. Use JSON integers for counts and integer coordinates. Rationals can be integers or quoted fractions such as "3/7" with a positive denominator. Avoid floating-point literals. Integer magnitudes are capped at $10^{60}$, fraction components at 60 digits. For untrusted inputs apply separate time and memory limits. This is a local witness checker.

## Certificate and argument

Use *lines* for 1 to 16 pairs $[x,c]$ of positive rationals sorted by strictly increasing frequency. Use *points* for 3 to 39 strictly increasing rational values of $t=e^\eta\ge1$, with odd list length, and *terms* for the series cutoff $N$ from 1 to 10,000. The product of the three counts is at most 120,000.

For $t>1$ write $a=x/t$, $b=xt$, $d=(b-a)/2$. Expand the Planck factor in positive exponentials. Uniform convergence in angle follows from $a>0$. Integrating $-u\exp[-m(a+d+du)]$ on $[-1,1]$ gives
$$
\frac{(md-1)e^{-ma}+(md+1)e^{-mb}}{(md)^2}.
$$
Reflection about zero makes each integral positive. Its magnitude is at most $e^{-ma}\int_{-1}^1|u|\,du=e^{-ma}$. The omitted sum lies between zero and $e^{-(N+1)a}/(1-e^{-a})$. At $t=1$ the integral is zero. To bound $e^{-a}$ and $e^{-b}$, halve the argument until it belongs to $[0,1]$, use alternating Taylor sums of orders 37 and 38, then square back with outward rounding on a grid of mesh $2^{-152}$. Products, signed coefficients and series sums are enclosed outwards.

Each odd-indexed lower endpoint must exceed its two adjacent upper endpoints, counting from zero. Each resulting interval has an interior maximum and the interiors are disjoint. The drag is real analytic for $t>1$ by local uniform analyticity of the integrand, and nonconstant by the strict inequalities. Therefore these maxima are strict. The example uses strengths 1 and 650 at frequencies 1 and 40.

## Checks

The [regression tests](test.py) include malformed inputs, known controls and rejected changes. The [replay log](../check_output.txt) records the runs. No external grading service is involved.
