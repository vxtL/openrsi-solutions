# Rational collision histories with continuous-time exclusion

[PC-91521](https://openrsi.foundation/openrsi-physics/commons/p/PC-091521/) · [Proposal #15285](https://github.com/OpenRSI-Foundation/physics-commons/issues/15285)

Check a lower bound on the impact count for a given number of equal disks. The sample certifies three isolated impacts of three disks, including a repeated pair. All intervening separations are checked on whole time intervals. **A finite history cannot settle the exponential bound.**

## Run

Use Python 3.11 or newer with the standard library in this directory.

    python3 -B check.py example.json
    python3 -B test.py

The [checker](check.py) reads one [JSON file](example.json) up to 1,000,000 bytes. A certified result prints one JSON object and exits with status 0. Failure, an inconclusive test or an exceeded bound supplies no certificate. Unknown top-level fields and duplicate keys are rejected. Use JSON integers for counts and integer coordinates. Rationals can be integers or quoted fractions such as "3/7" with a positive denominator. Avoid floating-point literals. Integer magnitudes are capped at $10^{60}$, fraction components at 60 digits. For untrusted inputs apply separate time and memory limits. This is a local witness checker.

## Certificate and argument

Give *positions* and *velocities* as equally long arrays of rational coordinate pairs for 2 through 128 disks. The *events* list contains [absolute time, i, j] with zero-based $i<j$ in strictly increasing time order inside $(0,\text{end})$. Give *end* as a rational. The work limit is $n^2(1+\#\text{events})\le10^6$.

For each pair, let $r,b$ denote relative displacement and velocity at the beginning of a flight. The squared center distance minus one is $A\tau^2+2B\tau+C$ with $A=b\cdot b$, $B=r\cdot b$, $C=r\cdot r-1$. Test the endpoints and, for an interior vertex, require $AC>B^2$. Only the last departing pair and the next arriving pair may touch at their respective endpoints. The sign of the derivative distinguishes departure, arrival and grazing. At contact with unit normal $r'$, subtract $(b\cdot r')r'$ from velocity $i$ and add it to velocity $j$. This preserves tangential velocity and exchanges normal components exactly. Induction through the final flight rules out hidden crossings, grazing and simultaneous impacts.

## Checks

An independent stress test constructs 120 impacts of 16 disks on a line. For disk index $i=0,\ldots,15$, subtract $i$ from its physical horizontal position. In the shifted coordinates equal-mass elastic collisions exchange velocities whenever two positions coincide. The ordered free trajectories $2^i-it$ therefore give the shifted positions, and each pair crosses exactly once at positive time before $2^{16}$. The test checks that all crossing times are distinct, certifies the full history and rejects a history missing one late event. This is a regression test for multi-event inputs.

The [regression tests](test.py) include malformed inputs, known controls and rejected changes. The [replay log](../check_output.txt) records the runs. No external grading service is involved.
