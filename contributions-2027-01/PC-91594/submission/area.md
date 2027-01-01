# A fixed stability region larger than three quarters of the belt

This refinement combines the [weighted deficit theorem](proof.md) with the grid and area lemmas in the [fixed proof accompanying #15995, Sections 2–5](https://github.com/gitchw/physics-commons-contributions/blob/d08661c10cdf29fbd98394c285eafb868174854a/pc91594/proof.md). The area estimate for **exact** optimizers belongs to that submission. We apply its geometric tools to a zero set of dual coefficients to obtain a linear estimate for **all feasible pairs**.

There exist a single measurable $E\subset B$ with $|E|>3|B|/4$ and $C<\infty$ such that
$$
 \int_E|g_1-g_2|\,d\Omega\le C(2A_*-A_1-A_2)
$$
for every two feasible maps. No effective value of $C$ is asserted.

## Half-period symmetry and the zero set

Let $U$ rotate longitude by $\pi$. If $g$ is feasible then so is $-g\circ U$ at the same amplitude. Apply the weighted bound to both and average. By convexity of $|k|-gk$ in $k$ we may use the antisymmetrized weight $(k-k\circ U)/2$ in that bound. Continue to denote it by $k=L(b,R)$. The new $b$ is the half-difference under a phase shift of $\pi$ and the new $R$ the half-difference under $U$. Write $R(n)=a\cdot n+n^T Qn$. Importantly $a_x$ is unchanged and nonzero.

Use periodic measurable representatives. Let $S$ be the belt zero set of this weight. It is invariant under $U$ up to null sets. As in the cited proof, join lifted real phases $u<v<u+2\pi$ by an undirected edge when the pair is a two-dimensional density point of the lifted $S$. We need to rule out every path between a phase and its translate by a nonzero multiple of $\pi$. The argument below works on the weight itself, without assuming that its zero set is a slack set of any optimizer.

Let $W(t)$ be the five coefficients of the restriction of $R$ to the plane with orthonormal frame $e(t),f(t)$. Put $B(t)=b(t)+tW(t)$ using real lifts. An arc in $S$ satisfies
$$
 B(v)\cdot\Phi_v=B(u)\cdot\Phi_u.
$$
The linear part of $B(t)\cdot\Phi_t$ is $A(t)\cdot n$ for a tangent vector $A(t)$. Consequently $A(t+2\pi q)-A(t)$ is $2\pi q$ times the orthogonal projection of $a$ onto that tangent plane.

## Transport of the linear component

Suppose there is such a path. If needed concatenate a translate to have total displacement $2\pi q\ne0$. Following the sampling argument of Section 3 of the cited proof, choose a list of 12 nearby phases at each path vertex. The last list equals the first plus $2\pi q$. The other lists are independently sampled, also at repeated vertices. There are at least two steps. For each consecutive pair of lists all 144 arcs may be required to lie in $S$ at once. Indeed the failure probability for each pair tends to zero as the intervals shrink by the density assumption. There are finitely many pairs and neighboring lists are independent. We can also require the generic grid conditions of Section 2 on each step.

In half-angle coordinates $x=\tan(u/2)$ and $y=\tan(v/2)$ the normal is a signed normalization of
$$
 N(x,y)=(1-xy,x+y,-\sqrt2(1+xy)).
$$
This formula is symmetric in its arguments. Use increasing phases to fix the sign for the physical arc, even for a backward step. Put $D=N\cdot N$. After multiplying the equality by $D$, the quadratic part is an array in $V_3$, the sum of row and column polynomials of degree at most two in the opposite variable. The linear part belongs to $M\odot V_2$ with entries of $M$ the signed square roots of $D$, and $V_2$ defined in the same way with degree at most one. By the **direct-sum lemma of Section 2**, valid for generic lists and all signs, the linear part vanishes separately. Thus for neighboring sampled phases $u_i,v_j$,
$$
 A(u_i)\cdot N(x_i,y_j)=A(v_j)\cdot N(y_j,x_i).
$$

For list $\ell$ write $X_\ell$ for the matrix with rows $(1,x_i)$ and $P_\ell$ for the two coefficients of $A(u_i)\cdot N(x_i,y)$ in $(1,y)$, row by row. Then
$$
 P_\ell X_{\ell+1}^T=X_\ell P_{\ell+1}^T .
$$
All $X_\ell$ have rank two. Using a right inverse of $X_{\ell+1}^T$ gives $P_\ell=X_\ell C_\ell$ and then $C_{\ell+1}=C_\ell^T$. The last matrix minus the first is skew-symmetric, including the possibility of zero. But $X_{\rm last}=X_0$ and $N(x_i,y)$ belongs to the tangent plane at $u_i$ for every $y$. The lifted increment of $A$ consequently gives
$$
 C_{\rm last}-C_0=2\pi q
 \begin{pmatrix}a_x-\sqrt2 a_z&a_y\\ a_y&-a_x-\sqrt2 a_z\end{pmatrix}.
$$
This is symmetric and nonzero. The contradiction proves the required path exclusion.

## Area and the deficit

The hypotheses of the measurable partition and spherical area argument in Sections 4–5 of the cited proof now hold for $S$. In detail, the density edges recover the set almost everywhere, the graph is invariant under simultaneous translation by $\pi$, and no component meets a nontrivial translate of itself. The partition gives a measurable tile of length $\pi$ whose translates contain both endpoints of almost every edge in the same tile. The area lemma for the inclination $s^2=2/3$ yields $|S|<|B|/4$. These two steps use only the geometry of the graph, with no optimality hypothesis on the set.

Choose $\delta>0$ small enough that $E=\{|k|\ge\delta\}$ still has area strictly larger than $3|B|/4$, by continuity of measure from below. Apply the deficit bound to both maps and take $C=1/\delta$. The integral control makes no assertion on the remaining belt and does not establish uniqueness.
