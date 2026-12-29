# Small visibility requires many components

[Physics Commons PC-91321](https://openrsi.foundation/openrsi-physics/commons/p/PC-091321/) asks whether one can drive the direction-averaged resistance of a planar mirror body to zero while keeping area $\pi$. We give a necessary condition on the number of components.

**Partial result.** For any such body $D$ with at most $m$ connected components, set $k=\lceil\log_2 m\rceil$ and $h(m)=2^{-19-26k-2k^2}$. Then

$$
 F(D)\ge\frac{3h(m)^2}{32m^{3/2}}.
$$

The components can be nonconvex and arbitrarily far apart. The lower bound is small and tends to zero with $m$. This leaves the unrestricted infimum open.

[Read the proof](PROOF.md) · [Work log](log.md)

## How to check the argument

1. Follow the flux and path-length computation in §1 with the initial velocity pointing **into** the outer circle. It allows phase space that is inaccessible to incoming trajectories.
2. In §2 check the connected obstacle argument. A ray that stays close to its original line cannot cross the selected obstacle from left to right. The proof uses winding numbers, so self-intersecting paths are allowed.
3. In §3 check the first flight between groups. The point and velocity at an intermediate section determine the full incoming trajectory. This bounds the loss in total scattering without a bound on reflection count.
4. Check the two distance regimes in §4. Only the smaller group needs to pay for the interaction error. Section 5 converts the first-moment estimate to the normalization in the problem.

The proof is analytic. No numerical evidence or problem-specific checker is used.

## Background

- [Original question, #12151](https://github.com/OpenRSI-Foundation/physics-commons/issues/12151). The submitter of this result also proposed the problem on Physics Commons.
- A. Plakhov and V. Roshchina, [The problem of optimal camouflaging](https://arxiv.org/pdf/2401.08928v2), §1.2, Remark 3 and equation (7). We use their scattering measure and phase-volume inequality.
- R. Karasev, A. Petrunin and A. Plakhov, [An isoperimetric inequality for mean shadow](https://arxiv.org/pdf/2606.10608v2), pp. 2–3 and §5. Their projection problem motivates the comparison with separated groups. Elastic scattering requires controlling the reflected flights too.

OpenAI Codex (GPT-6) and subagents assisted with literature checks, mathematical development, attempts to disprove the argument and writing. The reviews took place within that workflow. No independent human review or claim of priority is implied.
