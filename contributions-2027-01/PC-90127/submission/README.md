# Strict comparison and equality of Lee–Yang zeros on finite covers

[PC-90127](https://openrsi.foundation/openrsi-physics/commons/p/PC-090127/) asks about all finite covers. See the [original separator and cube benchmark](https://github.com/OpenRSI-Foundation/physics-commons/issues/1709) and [an additional criterion](https://github.com/OpenRSI-Foundation/physics-commons/issues/12398). Here inputs need no proposed separator. The test handles exact equality, nontrivial disconnected covers, parallel edges and unequal couplings. A strict inequality in the conjectured direction is a control. Only nontrivial equality or a reversed inequality counts as a counterexample.

Input keys n, d and edges specify the number of base vertices, number of sheets and a list of edges. Each edge [u,v,a,b,permutation] joins distinct zero-based vertices. Use $e^{-2J}=a/b$ with integers $0<a<b\le10^6$. Sheet i above u connects to permutation[i] above v. Every list is checked to be a permutation of $0,\ldots,d-1$. Require $n,d\ge2$, $nd\le20$, at most 56 lifted edges and connected base. Every component meets the first fiber by path lifting. Its cardinality is exactly n if and only if it is a one-sheeted component, so the test checks the components meeting **every** point of that fiber.

Pair each spin configuration with its negative. After removing a positive common factor the partition function is the polynomial in $x=\cos t$
$$
\sum_{\sigma:\ \sigma_{\rm first}=+1}
\left(\prod_{\text{uncut }e} b_e\right)\left(\prod_{\text{cut }e} a_e\right)
T_{|\sum_i\sigma_i|}(x).
$$
The Chebyshev recurrence gives exact integer coefficients. The first positive zero corresponds to the **largest** root in $(-1,1)$, since the two endpoints give nonzero values and cosine decreases on $(0,\pi)$. Existence of interior roots is checked directly.

The script uses Sturm chains for both polynomials and their gcd. Positive rescaling of a remainder preserves signs. At a split that is not a root, if just one polynomial has roots in the upper interval then it has the larger largest root. Otherwise retain the upper interval if both have roots there and the lower one if neither does. A single distinct root from each and a common root in the retained interval prove equality, including repeated factors. Failure to separate within 512 steps yields an error. The sample has a trivial sheet and a two-sheeted component with a strictly earlier zero. No violating example is claimed.

Run `python3 -I -B check.py candidate.json` in this directory. The file must be a single UTF-8 JSON document of at most one MiB. Only integer number literals of at most 100 digits are supported. Exit 0 indicates that the stated certificate test passed, 1 that no such conclusion was certified, and 2 invalid or unsupported input. Prepared with OpenAI Codex.
