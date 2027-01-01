# Two-sided decay brackets from exact Hurwitz tests

[PC-91557](https://openrsi.foundation/openrsi-physics/commons/p/PC-091557/) · [Proposal #14382](https://github.com/OpenRSI-Foundation/physics-commons/issues/14382) · [#15925](https://github.com/OpenRSI-Foundation/physics-commons/issues/15925) · [#15941](https://github.com/OpenRSI-Foundation/physics-commons/issues/15941)

Certify the decay rate interval for an explicit admissible stiffness profile. The two-mass control satisfies 0.01 below the decay rate and 0.25 as an inclusive upper bound. **The upper bound concerns one profile. No upper bound for the optimized rate or its limit follows.**

## Run

Use Python 3.11 or newer with the standard library in this directory.

    python3 -B check.py example.json
    python3 -B test.py

The [checker](check.py) reads one [JSON file](example.json) up to 1,000,000 bytes. A certified result prints one JSON object and exits with status 0. Failure, an inconclusive test or an exceeded bound supplies no certificate. Unknown top-level fields and duplicate keys are rejected. Use JSON integers for counts and integer coordinates. Rationals can be integers or quoted fractions such as "3/7" with a positive denominator. Avoid floating-point literals. Integer magnitudes are capped at $10^{60}$, fraction components at 60 digits. For untrusted inputs apply separate time and memory limits. This is a local witness checker.

## Certificate and argument

Give *springs* as 2 to 32 rational stiffnesses from the damped end toward the wall, each in $[1,1+\epsilon]$. Supply positive *epsilon* and rational *lower* and *upper* with $0\le l<h$.

Set $k_0=0$ and start with $p_0=1,p_{-1}=0$. Expansion of the tridiagonal characteristic determinant gives
$$
p_i=(s^2+\mathbf1_{i=1}s+k_{i-1}+k_i)p_{i-1}-k_{i-1}^2p_{i-2}.
$$
For two unit springs this yields $1+2s+3s^2+s^3+s^4$. The roots of $p_n(z-b)$ are the original exponents shifted right by $b$. All are strictly in the left half-plane exactly when $\gamma>b$. By the Routh–Hurwitz criterion the leading Hurwitz determinants must all be positive. Each elimination pivot is the ratio of successive leading determinants until the first nonpositive one. Stopping there also handles zero determinants. Success at $l$ and failure at $h$ prove $l<\gamma\le h$ using only rational arithmetic. The normalized lower endpoint $2nl/\epsilon$ is also valid for the optimum at these fixed parameters.

## Checks

The [regression tests](test.py) include malformed inputs, known controls and rejected changes. The [replay log](../check_output.txt) records the runs. No external grading service is involved.
