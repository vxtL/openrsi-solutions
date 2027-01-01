# PC-90221 · Simultaneous Dicke containment by Clifford phase states

[Physics Commons PC-90221](https://openrsi.foundation/openrsi-physics/commons/p/PC-090221/) · What is the asymptotic exponential growth rate of the minimum stabilizer span of the n-qubit symmetric subspace?

Prove a finite upper bound on the joint stabilizer span of all Dicke vectors.

Input is [n,descriptors]. A descriptor [fixed,value,phase,edges] fixes the masked computational bits, assigns uniform amplitudes on the remaining bits, then applies local S powers and controlled-Z gates. These are stabilizer vectors by construction. Each amplitude lies in the Gaussian integers after dropping the column normalization. Include each vector and its multiple by i in the realification. Rank over the rationals now equals twice the complex rank. Add every unnormalized Dicke vector and check that rank does not increase.

The sample gives six stabilizer rays spanning the six-dimensional symmetric subspace for n=5. This finite equality yields no record for the asymptotic exponent.

## Replay and certification boundary

Run `python3 -B check.py example.json` and `python3 -B test.py` with Python 3.9 or newer. Only the standard library is required. The JSON object has exactly three keys. The integer `pc` selects this problem, `input` contains the integer arrays described above, and `claim` must match every recomputed output field. Exact fractions in strings use lowest terms. Indexing starts at zero unless stated otherwise.

The file limit is 1.5 MB. Input integers have magnitude at most 10^12. Use process limits for untrusted input. Exhaustion, missing data or a nonzero exit confers no verdict. Only the displayed conclusion about this certificate is checked.

```json
{"upper": 6, "complex_span_dimension": 6, "optimal_by_dimension": true}
```

Earlier work is linked for comparison. Its proofs are not part of the certificate.

[#2337](https://github.com/OpenRSI-Foundation/physics-commons/issues/2337) · [#8307](https://github.com/OpenRSI-Foundation/physics-commons/issues/8307)

## Coverage and comparison

The test concerns a single finite family of stabilizer states. It checks containment of every Dicke vector in the same span, complementary to the asymptotic upper bound in [#2337](https://github.com/OpenRSI-Foundation/physics-commons/issues/2337).

Use 1 to 9 qubits and 1 to 96 rays. A certified span of size n+1 meets the dimension lower bound for this n. No asymptotic extrapolation is made.
