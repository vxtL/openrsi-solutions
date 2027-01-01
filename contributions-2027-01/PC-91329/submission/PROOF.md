# Soundness of the robust ambiguity certificate

## 1. Spinors and measurement data

Write the standard Pauli matrices as $X,Y,Z$. For each complex coordinate $z$ use the orthonormal pair
$$
u(z)=\frac{(1,z)^T}{\sqrt{1+|z|^2}},\qquad
v(z)=\frac{(-\bar z,1)^T}{\sqrt{1+|z|^2}}.
$$
Write $U,V$ for the respective threefold products at $z_1,z_2,z_3$. Given a real parameter $t$, set $\xi=(1-it)/\sqrt{1+t^2}$. Consider the orthogonal states
$$
\psi_\pm=(U\pm\xi V)/\sqrt2.
$$
This parameterization implements the GHZ obstruction of [#13426, Lemma 1](https://github.com/hmyuuu/OP/blob/c397d28c6bdac77a0eb5f92baab84be9122ffd72/problems/pc-091329-3qubit-pure-tomography-6-settings/proof.md).

For a nonzero real axis $a=(x,y,w)$, put $b=x+iy$. Direct multiplication gives
$$
g(a,z)=(1+|z|^2)\langle v(z)|(xX+yY+wZ)|u(z)\rangle
=b-2wz-\bar b z^2.
$$
The differences of one- and two-site correlations vanish because at least one inner product $\langle v|u\rangle$ occurs. For row $i$ the three-site difference is twice
$$
F_i(z,a,t)=\operatorname{Re}\left[(1+it)\prod_{j=1}^3 g(a_{ij},z_j)\right]
$$
divided by the strictly positive $\sqrt{1+t^2}\prod_j[(1+|z_j|^2)\|a_{ij}\|]$. Thus $F=0$ equalizes all correlations. Each joint outcome probability is a linear combination of these correlations by the expansion of the product of three projectors $(I\pm \hat a\cdot\vec\sigma)/2$. Zero components in an axis are allowed. The input check excludes the zero vector anywhere in each axis box.

## 2. Exact majorants

Fix a branch center $c$ and radius $r$. Use the real coordinate sup norm on three complex coordinates, so $\|h\|_\infty\le r$ implies $|h_j|\le Hr$ for $H=141422/100000>\sqrt2$. Let $a^0$ denote the central axes. Denote the coordinate and phase bounds by $\delta$ and $\sigma$.

Compute $f=F(c,a^0,0)$ and its real $6\times6$ Jacobian $J$ with respect to $c$. At one site write $g_0=g(a^0,c_j)$ and $g_1=-2w-2\bar b c_j$, with central coefficients. Its Taylor polynomial is exactly $g_0+g_1h_j-\bar b h_j^2$. Thus for each row the two Jacobian entries at site $j$ are $\operatorname{Re}D_j,-\operatorname{Im}D_j$, where $D_j=g_1\prod_{k\ne j} g(a^0_{ik},c_k)$. Gauss–Jordan elimination over the rationals rejects a missing pivot and otherwise computes the exact inverse $R=J^{-1}$.

Let $m(z)$ be the program's upward bound for $|z|$. For nonzero rational complex $z$ with $|z|^2=p/q$, it is
$$
2^{-48}\left(1+\left\lfloor\sqrt{\lfloor 2^{96}p/q\rfloor}\right\rfloor\right).
$$
For zero it is zero. Put $k=m(c_j)$. The following polynomials with nonnegative coefficients bound the central factor and its change due to arbitrary axis perturbations, respectively, with the indeterminate $s$ bounding $\|h\|_\infty$.
$$
A_j(s)=m(g_0)+H m(g_1)s+H^2m(b)s^2,\qquad
B_j(s)=\delta[H+2(k+Hs)+H(k+Hs)^2].
$$
Indeed $|\Delta b|\le H\delta$ and $|\Delta w|\le\delta$. Each term bounds the corresponding homogeneous product of complex increments in absolute value, before summation.

For each row form
$$
P_i(s)=(1+\sigma)\prod_j(A_j(s)+B_j(s))
-\left[\prod_j A_j(s)\right]_{\le1}
$$
where the bracket retains degrees zero and one only. Then
$$
E_i(h)=F_i(c+h,a,t)-f_i-(Jh)_i
$$
has absolute value at most $P_i(r)$ and Lipschitz constant at most $P_i'(r)$ on the box. To see why the subtraction is valid, expand in labeled monomials. The subtracted coefficients remove precisely the majorant contributions having no phase perturbation, no axis perturbation and at most one increment factor. Those exact terms have already entered $f+Jh$. Each retained product of degree $k$ changes by a telescoping sum with $k$ terms. In each, a complex increment is replaced by its difference, of modulus at most $H\|h-h'\|_\infty$. This yields the derivative majorant, uniformly for fixed admissible axes and phase.

## 3. Contraction and quantifiers

For any allowed real axes and $t$, use
$$
T(h)=h-RF(c+h,a,t)=-Rf-RE(h).
$$
The two strict tests are
$$
\max_j\frac{|(Rf)_j|+\sum_i|R_{ji}|P_i(r)}r<1,\qquad
\max_j\sum_i|R_{ji}|P_i'(r)<1.
$$
The first maps the closed cube strictly into itself. The second makes the map a contraction. The fixed point exists and is unique in this cube, and $R$ is invertible, so it solves all six equations. Iterates starting from zero are continuous in $(a,t)$ and converge uniformly because the bounds hold over the entire parameter box. Their limit is continuous. This proves the order of quantifiers

$$
\forall a\ \forall t\ \forall\text{ certified branches }b\ \exists z_b(a,t)
\quad F(z_b(a,t),a,t)=0 .
$$

## 4. Distinctness

The span of an unordered ambiguous pair contains exactly two product rays, $U$ and $V$. In the local bases a nontrivial combination with both coefficients nonzero has Schmidt rank two across the first site versus the rest. Therefore equal unordered state pairs must have either identical ordered product rays or exchanged product rays.

For equality without exchange the coordinates $z_j$ must coincide. Different branch cubes are separated along at least one real coordinate. Within a single branch equality of the unordered pair also requires $\xi=\pm\xi'$. The real part is positive, so $t=t'$.

Exchange requires $1+\bar z_j z_j'=0$ at every site. For two cubes with centers $c,d$ and radii $r,s$, the checker requires that at some site
$$
|1+\bar c_jd_j|>H[s\,m(c_j)+r\,m(d_j)]+H^2rs.
$$
Expansion of the product excludes exchange at that site. This test includes each cube paired with itself. Thus the 16 certified families in the example are injective and mutually disjoint as sets of unordered pairs, for every fixed choice of the axes.

## 5. Independent comparison at the center

The optional comparison reproduces the winding criterion in [#14079](https://github.com/JD-AI-Research-Labs/physics-commons-pc91329/blob/476f8ef04fc89a2d2eb4ab63f7d40e02473e8ef4/degree.md) by Cramer's rule. It only concerns the integer center of the example.

For distinct rows $h,k$, distinct sites $p,q$ and either sign $\epsilon$, take frame numerators $e_x=(a_y,-a_x,0)$, $e_y=a\times e_x$ at $a=a_{hp}$ and analogously $f_x,f_y$ at $a_{kq}$. The frames are proportional to $e_x+i e_y/\sqrt P$ and $f_x+i\epsilon f_y/\sqrt Q$ where $P,Q$ are the squared axis lengths. On the remaining site write a complex vector as $u+i\sqrt P\,v$. For each remaining row let $a,b$ be its two dot products with $e_x,e_y$, and $c,d$ those with $f_x,\epsilon f_y$ at their sites. With $D=PQ$, the two coefficients multiplying the remaining axis in the real-linear matrix $L$ are
$$
Dac-bd\sqrt D,\qquad -Dbc-Pad\sqrt D.
$$
This is the real contraction multiplied by the positive factor $D$. All computations use pairs of integers for elements $x+y\sqrt D$. Squared comparisons determine signs even for square $D$.

The first four columns $M$ of $L$ are nonsingular in every tested case. Choose a kernel basis $u_0,v_0$ by taking the two free coordinates to be the columns of $(\det M)I_2$ and solving the four pivot equations by signed determinants. The orientation factor is $\operatorname{sign}\det M$, by block elimination on $L$ stacked with the two kernel rows. On this plane use the quadratic map
$$
Q_0(u,v)=(u\cdot u-Pv\cdot v,\ 2u\cdot v)
$$
whose components encode the null-frame constraint up to a positive scale. Twice the image of the unit parameter circle in the chosen basis is the ellipse
$$
C+D_0\cos(2\theta)+E\sin(2\theta),
$$
where $C=Q_0(u_0)+Q_0(v_0)$, $D_0=Q_0(u_0)-Q_0(v_0)$ and $E=Q_0(u_0+v_0)-C$. The origin lies inside exactly when
$$
\det(D_0,E)^2>\det(C,E)^2+\det(D_0,C)^2.
$$
The comparison rejects equality and zero area. Inside, the half-winding is the orientation factor times the sign of the area. Outside it is zero. All 90 four-term sums vanish. This is a comparison of sufficient tests, with no converse assumed.

Finally, the exact squared cosines at a site are $(a\cdot b)^2/[(a\cdot a)(b\cdot b)]$. The 45 values are distinct and strictly between zero and one. A symmetry permuting settings or sites would preserve these edge labels and hence fix every site and every pair of rows individually. Thus it fixes each row.
