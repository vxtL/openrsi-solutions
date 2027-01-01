# Enclosed critical-weight comparisons for arbitrary site patterns

[PC-91553](https://openrsi.foundation/openrsi-physics/commons/p/PC-091553/) · [Proposal #15693](https://github.com/OpenRSI-Foundation/physics-commons/issues/15693) · [#15927](https://github.com/OpenRSI-Foundation/physics-commons/issues/15927) · [#15807](https://github.com/OpenRSI-Foundation/physics-commons/issues/15807)

Compare a specified periodic set of attractive sites with the equally spaced set at the same density. The balanced pattern has a strictly larger threshold than the consecutive pattern for two sites in period four and for seven sites in period fifteen. A strict reversal would disprove the proposed inequality. **Near ties, including equal thresholds, can remain undecided.**

## Run

Use Python 3.11 or newer with the standard library in this directory.

    python3 -B check.py example.json
    python3 -B test.py

The [checker](check.py) reads one [JSON file](example.json) up to 1,000,000 bytes. A certified result prints one JSON object and exits with status 0. Failure, an inconclusive test or an exceeded bound supplies no certificate. Unknown top-level fields and duplicate keys are rejected. Use JSON integers for counts and integer coordinates. Rationals can be integers or quoted fractions such as "3/7" with a positive denominator. Avoid floating-point literals. Integer magnitudes are capped at $10^{60}$, fraction components at 60 digits. For untrusted inputs apply separate time and memory limits. This is a local witness checker.

## Certificate and argument

Give *period* $T$ from 2 to 300 and *sites* as $k$ distinct residues in list order. Give *trial* and *balanced* as length-$k$ positive integer vectors bounded by $10^{20}$, for this order and the order $\lfloor iT/k\rfloor$, $0\le i<k$, respectively. The *steps* cutoff $N$ ranges from 20 to 2,000,000.

Put $a_n=C_n/4^n$ with $C_n$ Catalan and $M_{ij}(z)=\sum_{n\ge1,\ n\equiv j-i\bmod T}a_n z^n$ on attractive residues. Expand each eligible contact factor $1+w$ by marking the contact or skipping it. Between successive marks a path is an unrestricted Dyck segment, so in the normalized generating series each additional mark contributes the matrix $wM(z)$. The first mark has the analogous positive row starting from residue zero, and the final unmarked segment has the ordinary Catalan series including the empty path. At $0<z<1$ the marked sum converges exactly when $w\rho(M(z))<1$, by positivity. Continuity and strict monotonicity up to $z=1$ show the radius is below one exactly when $w\rho(M(1))>1$. The radius formula for a power series now gives $w_c=1/\rho(M(1))$.

Use the recurrence $a_n/a_{n-1}=(2n-1)/(2n+2)$ with downward rounding in units of $2^{-96}$. Each error is at most $n$ units, so $(N+1)^2$ units cover the total prefix error. Write $S$ for the sum of the rounded prefix in ordinary units and $E=(N+1)^2 2^{-96}$. Since $\sum_{n\ge1}a_n=1$, the total tail lies in $[\max(0,1-S-E),1-S]$. The tail in any residue differs from its mean by at most the first neglected term. Indeed the subsequences interlace in decreasing order, so their sums differ by at most that term. The last rounded prefix term plus $N+1$ units bounds it above. For each positive vector use the minimum and maximum enclosed ratios $(Mw)_i/w_i$ to bound the Perron root. A smaller root means a larger threshold. Only disjoint intervals produce a verdict.

## Checks

The [regression tests](test.py) include malformed inputs, known controls and rejected changes. The [replay log](../check_output.txt) records the runs. No external grading service is involved.
