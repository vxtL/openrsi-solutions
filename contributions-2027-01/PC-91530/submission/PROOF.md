# Exact periodic-word verification

Use $H(x,y)=(1+y-ax^2,bx)$ with $a=7/5$ and $b=3/10$ in the official test. The derivation also applies to the separate regression cases with $a>0$ and $0<b<1$.

## 1. A periodic word and the trapping region

For $p\ge1$ read every index modulo $p$. A real zero of
$$
F_i(x)=x_{i+1}-b x_{i-1}-1+a x_i^2
$$
gives a periodic point $z_i=(x_i,bx_{i-1})$ since $H(z_i)=z_{i+1}$. Conversely any periodic orbit supplies such a word. A smaller least period dividing $p$ is allowed.

The input gives $x_i\in[c_i-r_i,c_i+r_i]$. The vertices stored in the program, divided by 1000, are the four vertices of $Q$ in clockwise order. On the oriented edge starting at $u$ with direction $d$, the required inequality is $d_x(y-u_y)-d_y(x-u_x)\le0$. Its upper bound at site $i$ is
$$
d_x(bc_{i-1}-u_y)-d_y(c_i-u_x)+|bd_x|r_{i-1}+|d_y|r_i.
$$
This stays valid when indices coincide. The implementation clears positive denominators and checks all four inequalities for every site.

## 2. Nonlinear inclusion via a linear recurrence

For a trial error $e$ with $|e_i|\le r_i$, define
$$
u_i=-F_i(c)-ae_i^2,\qquad
M_i=\begin{pmatrix}-2ac_i&b\\1&0\end{pmatrix}.
$$
Solve the **linear** cyclic system $d_{i+1}=-2ac_i d_i+b d_{i-1}+u_i$ for $d$. This defines a continuous map $e\mapsto d$ once uniqueness of the linear solve has been certified. Its fixed points satisfy $F(c+e)=0$ by the exact quadratic expansion. The program bounds $u_i$ on the entire box by $[-F_i(c)-ar_i^2,-F_i(c)]$.

Set $y_i=(d_i,d_{i-1})^T$. The one-step affine map sends $y_i$ to $M_i y_i+(u_i,0)^T$. For any contiguous block write its affine data as $(M,v)$ and store additionally
$$
D=\det M,\qquad z=\operatorname{adj}(M)v.
$$
At a single step $D=-b$ and $z=(0,-u_i)^T$. If $L$ is earlier than $R$, the combined quantities are
$$
\begin{aligned}
M&=M_R M_L,& D&=D_R D_L,\\
v&=M_Rv_L+v_R,&
z&=D_R z_L+\operatorname{adj}(M_L)z_R.
\end{aligned}
$$
The last identity follows by multiplying $v$ by $\operatorname{adj}(M_L)\operatorname{adj}(M_R)$. Keeping $z$ separately avoids a final product of a potentially enormous matrix with a large forcing vector. All these are polynomial identities before interval enclosure.

For a full cycle beginning at site $i$, the closing equation is $(I-M)y_i=v$. Its determinant $\Delta=1-\operatorname{tr}M+D$ is independent of the cyclic starting site by cyclicity of trace and multiplicativity of determinants. If the enclosure from one starting site omits zero, every linear cyclic solve is unique. Indeed the two starting coordinates are determined by this closing equation and the recurrence propagates the rest. This also works at $p=1,2$ where neighboring indices may coincide. Since $\operatorname{adj}(I-M)=I-\operatorname{adj}(M)$ in dimension two,
$$
y_i=(v-z)/\Delta.
$$
For each cyclic starting site the program therefore requires the upper bound on $|v_1-z_1|$ (first component) to be strictly smaller than $r_i$ times the lower bound on $|\Delta|$. This proves a self-map of the compact convex box. Brouwer's fixed-point theorem gives an orbit. Uniqueness of the nonlinear orbit is unnecessary.

## 3. All cyclic rotations at linear operation count

A balanced tree stores combined affine data for each leaf interval and each internal segment. During descent a node is given the data for its complementary arc, in the order from the end of the segment back to its beginning. If the children are $L,R$ and the complement is $C$, the complement for $L$ is $R$ followed by $C$, and the one for $R$ is $C$ followed by $L$. At the root $C$ is empty. At each leaf its step followed by its complement is the required full rotation. This proves the traversal by induction. There are $O(p)$ constant-size interval compositions and logarithmic tree depth. Bit complexity also depends on precision and intermediate growth.

## 4. Stability

For every point of the box evaluate a separate interval product of
$$
T_i=\begin{pmatrix}-2ax_i&b\\1&0\end{pmatrix}
$$
in the order $T_{p-1}\cdots T_0$. At a real solution the physical derivative of $H$ is $\operatorname{diag}(1,b)T_i\operatorname{diag}(1,b)^{-1}$. The return map therefore has the same trace and determinant as this product. Its determinant is $D=(-b)^p$, computed independently of the matrix entries.

For real trace $T$ and $|D|<1$, both roots of $u^2-Tu+D$ are strictly inside the unit circle exactly when $|T|<1+D$. For a nonreal conjugate pair this follows from their common squared modulus $D$ and positivity of the polynomial at $\pm1$. For real roots positivity at both endpoints excludes a single root outside, and $|D|<1$ excludes both outside. The checker uses the lower endpoint of $D$ and the upper bound on $|T|$ in the strict comparison.

## 5. Arithmetic and scope

Every interval endpoint is an integer in units $1/S$, with $S=10^{\mathrm{places}+32}$. Integer products before division are exact. Lower endpoints round toward minus infinity and upper endpoints toward plus infinity. Multiplication considers all four signed endpoint products. The residual at the central word is formed with a common integer denominator before outward rounding. For an inclusion numerator with magnitude bounded by $N/S$ and determinant magnitude bounded below by $G/S$, a radius of $R/S$ gives the integer test $SN<RG$. Reported parts-per-million summaries round outwards after all decisions. No floating-point result enters the verifier.

This procedure certifies the existence of a sink inside $Q$ on a successful official input. Any failed test is inconclusive. In particular an overwide interval matrix may lose a real cancellation. No search over all possible periods is undertaken.
