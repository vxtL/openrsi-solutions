# A two-statistic penalty for a prescribed exponential geodesic

Partial result for [PC-91648](https://github.com/OpenRSI-Foundation/physics-commons/issues/16457), 1 January 2027. OpenAI Codex assisted with the proof, the literature comparison and the finite computation.

## Result

Give the vertices of $\{0,\ldots,n\}^2$ independent exponential rewards of mean one. For a fixed east/north word $\gamma$ from $(0,0)$ to $(n,n)$ write $p(\gamma)$ for its probability of maximizing total reward. Let $T_i$ indicate a turn between steps $i,i+1$. Put
$$
k=\sum_{i=1}^{2n-1}T_i,\qquad h=\sum_{i=1}^{2n-2}|T_{i+1}-T_i|,\qquad
B_n=-2n(1-\log 2)+\tfrac43\sqrt{2n}.
$$
Thus $h$ counts boundaries between straight and turning behavior. Uniformly over all $n\ge1$ and all such words,
$$
p(\gamma)\le C n^{-13/48}e^{B_n}
\left(\frac{149}{200}\right)^k
\left(\frac{239}{250}\right)^h. \tag{1}
$$

This improves the **uniform** per-turn base in [Kuang, #17538](https://github.com/OpenRSI-Foundation/physics-commons/issues/17538) from $(3/4)(111/112)^{1/3}$ to $0.745$, with an additional $0.956$ penalty for each change of turn indicator. For isolated turns, $h\ge2k-2$, giving a per-turn base $0.745(0.956)^2$. Kuang's separate bound for long straight runs can still be stronger. The comparison of a corner against all paths with few turns remains open. The finite enumeration below concerns local windows and implies a bound for arbitrary square sizes.

## 1. Tilt and reduction to local tests

We use [Titov's rearrangement and tilt, §§2–3](https://github.com/DTitovAI/physics-commons-research/blob/1887a28b4f5d66d1afff07a2c8faf5593621b7b4/pc-91648/proof.md) and [Kuang's slack integral and square estimate](https://github.com/fykuang02/open-problem/blob/ad79267ca6d6abd7307e089db1bde12306350373/problems/PC-91648/README.md). We specify which input from those arguments is needed.

Let $S$ sum the $2n-1$ interior rewards on $\gamma$. Label the times of east and north moves by $e_i,f_j$ respectively. The array with cell $(i,j)$ equal to the reward at $(i-1,j)$ if $e_i<f_j$, or at $(i,j-1)$ otherwise, uses every off-path vertex exactly once. Its square last-passage maximum $G$ satisfies $G\le S$ when $\gamma$ wins, by [Titov, #16739](https://github.com/OpenRSI-Foundation/physics-commons/issues/16739). Put $Z_n=\mathbb E e^{-G/2}$. The square estimate in Kuang gives
$$
2^{2n-1} Z_n\le C_0 n^{11/48} e^{B_n}.
$$
Only this last bound requires the random-matrix tail asymptotics. The argument below also gives an inequality with the exact normalization $2^{2n-1}Z_n$.

Under the tilted law, use independent rate-$1/2$ rewards on the path interior and independently reweight the off-path array by $e^{-G/2}/Z_n$. Let $\mathcal D$ be the local tests specified below. By change of measure,
$$
p(\gamma)\le 2^{2n-1}Z_n
\mathbb E_*[\mathbf1_{\mathcal D}\mathbf1_{S\ge G}e^{-(S-G)/2}].
$$
Each local comparison cancels all common vertices and requires a sum of a subset of on-path rewards to exceed a sum of off-path rewards. Partition the interior path sites into $m$ nonempty blocks of size at most nine with each comparison using sites from at most one block. Reserve one path reward per block. Given the array and all other path rewards, the local tests are infeasible or require only separate lower thresholds on the reserved rewards. After conditioning on passing, memorylessness makes $S$ a translate of a gamma variable of shape $m$ and rate $1/2$. Its density is bounded by $C_1/\sqrt m$, by Stirling's formula (and directly for $m=1$). The one-sided exponential has integral two. Thus
$$
p(\gamma)\le C_2 n^{-1/2}2^{2n-1} Z_n \Pr_*(\mathcal D)
\quad\text{since}\quad m\ge(2n-1)/9.
$$

Conditioned on the other off-path weights, each off-path reward has a density relative to a rate-$3/2$ exponential proportional to $e^{(w-G(w))/2}$, increasing because the maximum can grow by at most the increase in $w$. Each conditional law therefore stochastically dominates that exponential. As $\mathcal D$ is decreasing in the off-path rewards, its probability can only increase after replacing them by independent rate-$3/2$ variables. This follows by conditioning on one coordinate and integrating it against the comparison law, then iterating on the resulting decreasing function. Common rate rescaling now lets us use **rate one on the target and rate three off the target**.

## 2. The ten-step certificate

For exponential corner growth see [Alberts and Cator, §§5–6](https://arxiv.org/pdf/1907.00407#page=23). [Titov #16739](https://github.com/DTitovAI/physics-commons-research/blob/1887a28b4f5d66d1afff07a2c8faf5593621b7b4/pc-91648/proof.md) used equal-rate clocks and integer enumeration of order ideals. Here the two rates depend on a fixed target and the recursion discards transitions incompatible with that target.

For a ten-step word $w$, let $P(w)$ be its winning probability in its own endpoint rectangle, with the two rates just stated. Endpoints are shared by all competitors and can have rate one. Write $k_w,h_w$ for its statistics restricted to these steps. The exact finite lemma is
$$
\left(P(w)/(3/4)^{k_w}\right)^{36}
\le (149/150)^{40 k_w}(239/250)^{45 h_w}. \tag{2}
$$
[check.py](check.py) checks all $2^{10}$ words with integer arithmetic and rational comparisons. It uses no assumed maximizer and no symmetry reduction.

To reproduce the calculation, let $M,N$ be the two side lengths in sites and $H_x$ the number of completed vertices in column $x$, initially zero. A vertex completes at the maximum of its parent completion times plus its reward. Missing parents contribute time zero. By induction the completion time is its last-passage value. By exponential memorylessness, from a completed order ideal the next site is sampled proportionally to its rate among $(x,H_x)$ with $H_x<N$ and either $x=0$ or $H_{x-1}>H_x$.

The unique maximizing predecessor of each vertex is the parent whose completion enabled it. Consequently reject precisely when completing an off-target vertex enables a target vertex. Any target parent of a target vertex must be its designated predecessor, by diagonal level. The terminal win requires this predecessor choice at every target vertex, and these choices also suffice. This gives a recursion on heights alone with terminal value one, rejected edges contributing zero, and other edges weighted by rate divided by total enabled rate. No earlier parent-choice history needs to be retained on surviving branches.

The enabled sites form an antichain. At most one belongs to the target and their number is at most $\min(M,N)$. Thus all rate totals divide the least common multiple $D$ of the integers up to $3\min(M,N)$ with residues zero or one modulo three. The program multiplies by $D$ per transition, then divides the final numerator by $D^{MN}$. The [recorded output](checks.txt) includes the exact values for the alternating word and the tightest nonstraight word. The decimal display is not used in (2).

## 3. Offsets and boundaries

Fix one residue class modulo ten for starting steps. Use every complete ten-step window with starting index in that class, testing its chosen segment against every route between its endpoints. The nine interior path sites constitute a block. For each turn between steps not internal to a single such window, test the one-site flip at that turn. All other interior path sites, including each such turn, are singleton blocks. Every test is necessary for a global win.

All the rewards involved in a window after cancelling endpoints lie at its nine internal diagonal levels. Single flips at the other levels use distinct off-path sites. Therefore the comparisons for different blocks are independent under the replacement law. Each external flip has success probability $3/4$. For this offset the replacement probability is exactly
$$
(3/4)^k \prod_{w} P(w)/(3/4)^{k_w}.
$$
This uses the entire window competition rather than treating its internal comparisons as independent.

Take the geometric mean of the ten upper bounds, retaining their common prefactor. Across all offsets a turn is in nine ten-step windows on the infinite line, and a pair of neighboring turn indicators is in eight. Keeping only complete windows loses at most $2(1+\cdots+8)=72$ turn incidences and $2(1+\cdots+7)=56$ neighboring-pair incidences at the two edges combined. These bounds also apply if the whole word is shorter than ten steps, by counting windows protruding past either end. Hence the sums of $k_w$ and $h_w$ across all offsets are at least $9k-72$ and $8h-56$. Substituting (2) gives the factor
$$
(3/4)^k(149/150)^{k-8}(239/250)^{h-7}.
$$
The endpoint loss is an absolute constant. Combining with the slack and square estimates proves (1).

## Reproduction and scope

Run the following with Python 3.9+ and its standard library.

    python3 -B check.py
    python3 -B independent.py

The first program also tests that the same local criterion fails when either proposed factor is made slightly smaller. This does not rule out better global estimates. The second independently checks the clock computation and boundary counts. The power prefactor in (1) uses the cited prior estimate, which the scripts do not reprove.

The original asymptotic problem appears in [McKeown and Nakajima, Theorems 1–2](https://arxiv.org/abs/2608.11378). The three-row, finite-square and local corner results [#17688](https://github.com/OpenRSI-Foundation/physics-commons/issues/17688), [#17791](https://github.com/OpenRSI-Foundation/physics-commons/issues/17791) and [#17824](https://github.com/OpenRSI-Foundation/physics-commons/issues/17824) address different comparison regimes.
