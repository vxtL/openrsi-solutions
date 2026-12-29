# A directional crossing bound for planar mirror scattering

Partial result for [PC-91321](https://github.com/OpenRSI-Foundation/physics-commons/issues/12151). This strengthens the component-count estimate of [our earlier submission #13407](https://github.com/OpenRSI-Foundation/physics-commons/issues/13407). It leaves the unrestricted infimum open.

## Statement

Let $D$ be a compact planar mirror body as in the question, with finitely many connected components $K_i$. Write $u=(\cos\theta,\sin\theta)$ for the incoming velocity and $b$ for the signed offset along $u^\perp$. Use $d\mu=db\,d\theta$ with $\theta$ running over a full turn. Let $v$ be the terminal velocity after all reflections, including reflections between components, with $v=u$ on misses. Write $\beta=\arccos(u\cdot v)$ and

$$
 H=\mu\{\text{rays hitting }D\},\qquad I=\int |v-u|\,d\mu,\qquad
 F=\frac{3}{32\pi}\int |v-u|^2\,d\mu.
$$

For a unit transverse axis $t$ define $w_i(t)=\max_{a,b'\in K_i} t\cdot(b'-a)$, $W(t)=\max_i w_i(t)$ and $P=\int_{S^1}W(t)\,dt$. Angular measures throughout are in radians.

**Directional theorem.** For a unit normal $n$ and $t=n^\perp$,

$$
 N(n):=\mu\{(u\cdot n)(v\cdot n)<0\}\ \ge\ 4W(t). \tag{1}
$$

Consequently

$$
 \int\beta\,d\mu\ge 2P,\qquad I\ge 4P/\pi,\qquad
 F\ge \frac{3P^2}{2\pi^3 H}. \tag{2}
$$

**Corollary.** If $|D|=\pi$ and $D$ has at most $m$ components, then

$$
 F\ge \frac{6}{\pi^2 m^{3/2}}\quad(m\ge1),\qquad
 F\ge \frac32\sqrt m\,\sin^2(1/m)\quad(m\ge3). \tag{3}
$$

In particular $F>0.47529$ for at most two components, by the tangent estimate in §3. No containing radius, separation, convexity or component aspect ratio enters (3).

**Relation to earlier bounds.** The previous count-dependent estimate in [#13407](https://github.com/vxtL/openrsi-solutions/blob/2d9d8d42cdef6dad4e220a4850d4fd1551bb56ac/PC-91321/PROOF.md) loses a factor $h(m)^2$ from recursive splitting, with $h(m)=2^{-19-26k-2k^2}$ and $k=\lceil\log_2m\rceil$. Here the rays are counted in the full configuration, so no such splitting is needed. For one connected component the angular marginals of the scattering law along the convex hull already give a route to (1). See [Plakhov, §2.1](https://arxiv.org/pdf/math/0607129#page=5). The point here is the estimate for distinct components interacting through arbitrary sequences of reflections, even if their hulls overlap. The projection inequalities studied by [Karasev, Petrunin and Plakhov](https://arxiv.org/pdf/2606.10608v2#page=3) concern hit sets. We need the change of direction on those sets.

## 1. A capacity bound on a segment

We use the almost-everywhere escaping, finite, regular billiard trajectories of the question. See [Plakhov and Roshchina, §1.2, p. 3](https://arxiv.org/pdf/2401.08928v2#page=3) for the exterior billiard convention. The flux on a transverse section with unit normal $\nu$, arclength $d\sigma$ and velocity $w$ is $|w\cdot\nu|\,d\sigma\,d\arg w$. Indeed at fixed velocity the offset has absolute derivative $|w\cdot\nu|$ with respect to arclength. Specular reflection at a fixed point preserves both the angular measure and the absolute normal component. Successive regular flights and reflections therefore preserve this measure, working on countably many local charts partitioned by flight number.

For any fixed segment $S$, the integral over incoming rays of the number of transverse crossings of its free part is at most

$$
 |S|\int_{S^1}|w\cdot\nu|\,dw=4|S|. \tag{4}
$$

Even when one ray crosses repeatedly, each crossing uses a different pair (point, oriented velocity). Backward uniqueness recovers the entering line, and a repeated identical phase point would give a periodic orbit incompatible with escape. The section images of distinct crossings are thus disjoint up to null sets. Parts of the section inside the body or inaccessible from outside can only reduce (4). Tangencies, a flight through a specified point, a flight collinear with a specified segment, or an impact at a specified point can be discarded using the local line and boundary flux charts. More explicitly, for fixed velocity the tangent offsets to each smooth boundary arc are critical values of its arclength projection onto the transverse axis. They are null by the one-dimensional area formula. Integrate over directions and pull back through the preceding regular flights. A countable union handles every finite leg number. An interval of boundary overlapping the section will be handled separately below.

## 2. Counting passages between two open semicircles

Take $R$ large enough that $D$ lies strictly inside $B_R(0)$. Put $A=-Rt$, $B=Rt$. The open semicircles are distinguished by the sign of $n\cdot x$. Let $C_R$ be the measure of lines $|b|<R$ whose trajectory enters on one semicircle and exits on the other. The empty-disk value is $8R$, by counting straight lines across the diameter $[A,B]$ with (4), now with equality.

Pick any two fixed points $a,c$ in a single component $K$. Join $A$ to $a$ and $c$ to $B$ by polygonal connectors of total length at most $|A-a|+|c-B|+\varepsilon$. Each can have one intermediate vertex strictly inside the disk, chosen arbitrarily close to the segment midpoint. They may cross other components.

The connectors can be chosen so that almost surely no collision occurs on them. Indeed a regular trajectory has only finitely many collisions and almost surely none at $a$ or $c$. For each remaining collision the intermediate vertex that would place it on a leg is confined to a finite union of lines. Choose vertices with absolutely continuous laws in the small neighborhoods, then use Fubini. For these fixed connectors also discard the null sets of vertex hits and nontransverse free intersections. This perturbation handles even flat mirror faces coinciding with the original straight connectors.

**Every remaining passage between the semicircles crosses a connector in free flight.** Otherwise, detour the trajectory at its finitely many regular contacts with $K$ on the local free side. At each such contact join the points a time $h$ before and after it by a chord. Relative to the tangent, both endpoints have free-side normal height $h|w\cdot\nu|>0$ and the boundary varies in height by $o(h)$ over the relevant neighborhood. Thus the short chord is free for small $h$, and may reduce to a single point for normal incidence. The detours can be made disjoint from the connectors, which are compact and miss the contacts. We obtain a curve inside the disk except for its endpoints, avoiding the connected compact set formed by the two connectors and $K$. This set joins $A$ to $B$. Such a curve is impossible. For detail, take the local detours polygonal and extract a simple subarc between the entry and exit by subdividing at crossings and at the ends of collinear overlaps, then erasing loops in the resulting finite graph. This crosscut separates $A$ from $B$ by the Jordan curve theorem, as the four boundary points alternate. Connectedness suffices, even without a path in $K$.

Counting all connector crossings by (4) and letting $\varepsilon\downarrow0$ gives

$$
 C_R\le 4(|Rt+a|+|Rt-c|)=8R-4t\cdot(c-a)+o(1). \tag{5}
$$

The difference $8R-C_R$ is the integral of the difference of the empty and actual passage indicators. This difference vanishes on misses and is bounded in absolute value by the indicator of the fixed finite-measure hit set. For a hit, as $R\to\infty$, the normalized entry and exit points approach $-u$ and $v$ respectively. The empty normalized exit approaches $u$. Directions perpendicular to $n$ have zero incoming and outgoing measure by flux preservation. Thus the difference converges almost everywhere to the sign-change indicator in (1). Dominated convergence gives

$$
 N(n)=\lim_{R\to\infty}(8R-C_R)\ge4t\cdot(c-a).
$$

Take the maximizing pair and component for this fixed direction. This proves (1).

## 3. From angles to visibility

For a ray turning through $\beta$, the normals for which the velocity changes sign in projection have total angular length $2\beta$. Integration in (1) therefore gives $2\int\beta\,d\mu\ge4P$. The chord is $2\sin(\beta/2)\ge 2\beta/\pi$. Cauchy–Schwarz on the hit set now gives (2).

At fixed direction the offsets hitting the body are the union of the component projections. Each is an interval by connectedness. Hence $P\le H\le mP$. Some $K_i$ has area at least $\pi/m$. Its convex hull has at least that area and perimeter at least $2\pi/\sqrt m$ by the isoperimetric inequality. By Cauchy's projection formula, the full-turn integral of its width equals twice that perimeter. Thus $P\ge4\pi/\sqrt m$. Inserting these two bounds in (2) proves the first part of (3).

For the sharper estimate pad the hit set with zero-turn rays to measure $mP$. Its mean angle is at least $s=2/m$. For $m\ge3$ the tangent at $s$ to $f(x)=\sin^2(x/2)$ is a lower bound on $[0,\pi]$. This follows from convexity up to $\pi/2$ and concavity thereafter, once the endpoint $\pi$ is checked. There

$$
 f(s)+(\pi-s) f'(s)\le \pi s/2-s^2/4\le\pi/3-1/9<1 .
$$

Integrate the tangent bound, whose slope is positive, to obtain $F\ge \frac{3}{8\pi}mP f(2/m)$. This is the second part of (3).

For $m=1,2$ the same tangent argument works at $a=\pi/4$, since $f(a)+f'(a)(\pi-a)<1$ by $3\pi/4<1+\sqrt2$. This gives the additional estimate

$$
 F\ge\frac32\sqrt m\,\big[f(a)+f'(a)(2/m-a)\big].
$$

In particular $F\ge\frac34(\sqrt2-\pi/4)>0.4716$ for at most two components. For one component the known connected-body bound cited in the question is stronger.

Here is a small improvement for $m=2$. Choose $a=81/100$ and put
$$
 U=a^2/4-a^4/48+a^6/1440,\qquad V=(a-a^3/6+a^5/120)/2 .
$$
By alternating series, $U-a^8/80640\le f(a)\le U$ and $V-a^7/10080\le f'(a)\le V$. The endpoint test follows from $U+(355/113-a)V<1$. Therefore
$$
 F\ge\frac32\sqrt2\big[f(a)+(1-a)f'(a)\big]
 >\frac32(1.41421)\big[U-a^8/80640+(1-a)(V-a^7/10080)\big]>0.47529 .
$$
Both comparisons after the series estimates use rational arithmetic, reproduced in [check.py](check.py).

## 4. A placement-sensitive extension

Take an ordered list $K_{i_1},\ldots,K_{i_k}$ of components. Choose $a_j,c_j\in K_{i_j}$ and join $c_j$ to $a_{j+1}$ by additional connectors. The same crossing proof gives

$$
 N(n)\ge4\left[t\cdot(c_k-a_1)-\sum_{j=1}^{k-1}|c_j-a_{j+1}|\right]. \tag{6}
$$

In applying the proof, detour contacts with all selected components. For a given pair of endpoint components the minimal cost between them is the shortest path length on the finite graph with weights $\operatorname{dist}(K_i,K_j)$, since the arrival and departure points on each component may be chosen independently. Consequently the supremum is a maximum of finitely many continuous functions of $t$. Taking the supremum over these choices in place of $W(t)$ can improve (2) for aligned components. For example, for collinear equal disks viewed along their line of centers as transverse axis, the gaps cancel and the bracket is the sum of the diameters. This statement concerns that direction, without assuming independent scattering. A uniform bound on the unrestricted infimum would require further control when the number of components diverges.

## 5. An extra bound when components do not enter each other's convex hulls

Assume that $\operatorname{conv}(K_i)\cap K_j=\varnothing$ whenever $i\ne j$. All disjoint convex components meet this extra condition. Set $S_0=\sum_i H_i$, where $H_i=\int w_i(t)\,dt$ is the isolated hit measure for $K_i$. Then

$$
 A:=\int\beta\,d\mu\ge 2S_0-2\pi(S_0-H). \tag{7}
$$

Consider the disjoint union of the isolated scattering experiments restricted to hits. Its total mass is $S_0$, and its angular integral is at least $2S_0$ by (2). Discard events whose incoming leg before first impact meets another component. This loses mass $S_0-H$, since exactly one first component is selected on each full hit. Also discard events whose outgoing leg after last impact meets another component. This test alone has the same cost by reversal and conservation of flux. Each discarded event costs at most $\pi$ in angle. The intermediate flights stay in the convex hull of the isolated component. By hypothesis they are free of other components, so each retained event occurs unaltered in the actual experiment, with distinct entering lines. This proves (7). The hull hypothesis is important for the intermediate flights.

For instance, if $H\ge(1-\eta)S_0$ for a fixed $\eta<1/\pi$, then $A\ge2(1-\pi\eta)S_0$. Using $I\ge 2A/\pi$, $H\le S_0$ and $S_0\ge4\pi$ for area $\pi$ gives the component-count independent bound

$$
 F\ge\frac{6}{\pi^2}(1-\pi\eta)^2 .
$$

One can sharpen this by applying Cauchy–Schwarz only on the retained events. If the discarded mass is $xS_0$, then $x\le 2\eta$. The retained angular integral is at least $(2-\pi x)S_0$, so
$$
 F\ge\frac{3 S_0}{8\pi^3}\frac{(2-\pi x)^2}{1-x}
 \ge\frac{6}{\pi^2}\frac{(1-\pi\eta)^2}{1-2\eta}.
$$
The ratio in the middle is decreasing for $0\le x\le2/\pi$. The estimate on $S_0$ follows by applying the isoperimetric and projection bounds to each hull and summing. The conclusion excludes vanishing visibility for this restricted class even if both component count and enclosing radius diverge.

## Checks and provenance

For a disk of radius $r$, $\beta=2\arccos(|b|/r)$ on hits. Consequently $H=P=4\pi r$, $\int\beta\,d\mu=8\pi r$, $N(n)=8r$, $I=2\pi^2r$, and $F=r$. This gives equality in (1) and in the angular bound. The companion script checks the normalizations and constants. No simulation proves the theorem.

OpenAI Codex assisted the proof and checks. See [the research log](log.md) for the alternative approaches, references and limits of the review.
