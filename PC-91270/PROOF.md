# A necessary overlap bound for six bases on three qubits

Partial result for [PC-91270](https://github.com/OpenRSI-Foundation/physics-commons/issues/11397). Take six orthonormal bases of the full eight-dimensional Hilbert space, without restrictions on entanglement. Let $p_{ia}$ be their rank-one projectors, $(B_{ij})_{ab}=\operatorname{tr}(p_{ia}p_{jb})$, and $J$ the all-ones matrix. Put
$$
 \delta=\max_{i<j}\|B_{ij}-J/8\|_{\rm op}.
$$

**Theorem.** If the outcome probabilities determine all two-qubit marginals of an arbitrary three-qubit state, then
$$
 \sum_{i<j}\left(\sum_{a,b}(B_{ij})_{ab}^2-1\right)>\frac{261}{53},
 \qquad
 \delta>\sqrt{\frac{87}{1855}}>0.21656 .
$$
This is a necessary condition. The existence of a sufficient six-basis experiment remains open here.

**Prior bounds.** [Haoyu Sun, #12351, Theorem 4](https://github.com/DavetheSlayer/physics-commons-solutions/blob/65e21a2f2e32acf4e3bdf30c6732c8ff632a5aa1/pc-91270/proof.md#L123-L138) gives $3/25$. [Lu Wei's review #13279](https://github.com/OpenRSI-Foundation/physics-commons/issues/13279) already gives $1/5$ by the second moment argument recalled below. We improve the latter using the symmetry of two copies of each outcome and positivity of the weight-three block. The proof needs neither a classification of decoupled bases nor a codimension assertion about quadrics.

## 1. Frame identities

Use real Hilbert–Schmidt geometry on the traceless Hermitian matrices. Let $Q_k$ project onto normalized Pauli strings of weight $k$, with ranks $9,27,27$ for $k=1,2,3$. Let $P_i$ project onto the seven-dimensional traceless diagonal space of basis $i$, and $M=\sum_i P_i$. Thus $\operatorname{Tr} M=42$, where the capital trace acts on the operator space.

The span of the diagonal spaces must contain the ranges of $Q_1,Q_2$. Otherwise there is a traceless Hermitian direction orthogonal to every outcome but with a nonzero expectation against a weight-one or weight-two string. Opposite small perturbations of the maximally mixed state along it give equal outcome probabilities and distinct marginals. The whole span has dimension at most 42. Projection onto the weight-three space kills at least its 36 lower-weight dimensions. Therefore
$$
 C=Q_3 M Q_3\succeq0,\qquad \operatorname{rank} C\le6 .
$$
Write $t=\operatorname{Tr} C$.

For a pure outcome let $u_i$ be the squared Bloch length of qubit $i$ and $s_{ij}$ the sum of squared Pauli expectations on the nine strings supported exactly on $i,j$. Equal complementary purities give $(1+u_i+u_j+s_{ij})/4=(1+u_k)/2$. Summing gives $\sum s_{ij}=3$. Hence the squared weight-two projection of the outcome is $3/8$. The eight projectors of any one basis are orthonormal before removing the identity, so their centered frame operator is $P_i$. Thus
$$
 \operatorname{Tr}(Q_2 M)=18,\qquad \operatorname{Tr}(Q_1 M)=24-t .
$$

The map $x\mapsto\sum_a x_a p_{ia}$ is an isometry from $\mathbf1^\perp$ onto the range of $P_i$. The cross Gram matrix on this subspace is $B_{ij}$ restricted to it. The row and column sums are one, so
$$
 \operatorname{Tr}M^2
 =42+2\sum_{i<j}\big(\|B_{ij}\|_F^2-1\big)
 \le 42+210\delta^2. \tag{1}
$$
In Wei's estimate, the block complementary to weight two within the measurement span has trace 24 and dimension at most 15. Consequently $\operatorname{Tr}M^2\ge18^2/27+24^2/15=252/5$.

## 2. A stronger estimate using two copies

Include the identity projector $Q_0$ onto the normalized identity direction. Use the orthonormal Pauli basis $e_a=\sigma_a/\sqrt8$ including that direction. Define the Hilbert–Schmidt isometry
$$
 L(A)=\sum_{a,b} A_{ab}\,e_a\otimes e_b .
$$
The target space uses $\langle X,Y\rangle=\operatorname{tr}(X^\dagger Y)$. Let $S$ exchange the two full copies and $D=(I+S)/2$. Since every $p_{ia}$ is rank one,
$$
 Y=L(M+6Q_0)=\sum_{i,a}p_{ia}\otimes p_{ia},\qquad YD=Y.
$$

The coefficient matrix $C$ acts on $(\mathbb R^3)^{\otimes3}$ indexed by the three nonidentity Pauli labels at each site. Split the real $3\times3$ matrices orthogonally into scalar, skew and symmetric traceless parts labeled $0,A,H$. Denote by $C_\tau$ the component for a word of three labels. A word with an odd number of $A$'s vanishes since $C$ is symmetric. The component $C_{000}$ is $(t/27) I_{27}$.

The compression of right multiplication by a single-site physical swap to local coefficient pairs has entries
$$
 \tfrac14\operatorname{tr}(\sigma_a\sigma_c\sigma_b\sigma_d)
 =\tfrac12(\delta_{ac}\delta_{bd}-\delta_{ab}\delta_{cd}+\delta_{ad}\delta_{bc}),
 \qquad a,b,c,d\in\{X,Y,Z\}.
$$
It acts by $X\mapsto(X+X^t-\operatorname{Tr}(X)I)/2$, with eigenvalues $\lambda_0=-1/2,\lambda_A=0,\lambda_H=1$. The full swap is the product of the three local swaps. For an orthonormal product basis of coefficient matrices $E$ adapted to the words, extended by zero outside weight three, the matrices $L(E)D$ are orthogonal, with squared norms
$$
 h_\tau=\big(1+\prod_j\lambda_{\tau_j}\big)/2>0 .
$$
Indeed $\langle L(E)D,L(F)D\rangle=\langle L(E),L(F)D\rangle$, so the compressed swap suffices.

For $\tau\ne000$ these matrices are orthogonal to each of $L(Q_0),\ldots,L(Q_3)$. To see this, $8L(Q_i)$ is the $i$-th elementary symmetric polynomial of the three operators $2S_j-I$, where $S_j$ swaps the two copies of site $j$. This follows from $\sum_{\alpha=X,Y,Z}\sigma_\alpha\otimes\sigma_\alpha=2S_j-I$ locally. Thus $L(Q_i)D$ is a linear combination of products of local swaps and identities. Its weight-three by weight-three part in Pauli coordinates is a multiple of the identity on that block, orthogonal to $E$.

Apply Bessel's inequality to $Y$ with these four $L(Q_i)$ and the nonconstant $L(E)D$, each divided by its norm. Since $\langle Y,L(E)D\rangle=\langle Y,L(E)\rangle=\langle C,E\rangle$, subtracting the identity contribution 36 gives
$$
 \operatorname{Tr}M^2\ge
 12+\frac{(24-t)^2}{9}+\|C\|_F^2+
 \sum_{\tau\ne000}(h_\tau^{-1}-1)\|C_\tau\|_F^2 . \tag{2}
$$
Here $12=18^2/27$ and $t^2/27=\|C_{000}\|_F^2$.

## 3. Positivity and the rank bound

For a local matrix put $\mathcal R(X)=\operatorname{Tr}(X)I-X^t$. With matrix units $E_{ab}$ one has
$$
 \mathcal R(X)=\sum_{a<b}(E_{ab}-E_{ba})X(E_{ab}-E_{ba})^t .
$$
Applied to factor $j$ alone, this map preserves positivity even with the other factors present. Its eigenvalues on $0,A,H$ are $2,1,-1$. Therefore $\langle C,\mathcal R_j(C)\rangle\ge0$. Summing over the three sites and separating the scalar word gives
$$
 \sum_{\tau\ne000}(3n_0+2n_A)\|C_\tau\|_F^2\ge3\|C\|_F^2-t^2/3 , \tag{3}
$$
where $n_0,n_A$ count letters in $\tau$. For words with two skew factors the penalty in (2) is 1 and $3n_0+2n_A\le7$. Without skew factors the penalties for $n_0=0,1,2$ are $0,3,3/5$. Thus $h_\tau^{-1}-1\ge(3n_0+2n_A)/10$, with equality only for $HHH$ and permutations of $00H$ among nonconstant words of even skew parity. By (2), (3) and $\|C\|_F^2\ge t^2/6$,
$$
 \operatorname{Tr} M^2\ge 12+\frac{(24-t)^2}{9}+\frac{13}{10}\|C\|_F^2-\frac{t^2}{30}
 \ge 12+\frac{(24-t)^2}{9}+\frac{11t^2}{60}\ge\frac{2748}{53}.
$$
The last quadratic is minimized at $t=480/53$.

## 4. Ruling out equality

Equality would require $C=(t/6)\Pi$ for a rank-six orthogonal projection $\Pi$, since the minimizing $t$ is positive. Only the words just listed and the scalar part can remain. Thus with $I=I_3$,
$$
 \Pi=\frac29 I_{27}+A_1\otimes I\otimes I+I\otimes A_2\otimes I+I\otimes I\otimes A_3+T_{HHH},
$$
where each $A_i$ is symmetric traceless. This is invariant under transposition on each factor. Equality in (3) forces $\langle\Pi,\mathcal R_j(\Pi)\rangle=0$ at each site. Write $B_j=\operatorname{Tr}_j\Pi$ for the two-factor partial trace, putting factor $j$ first. The positive matrices $\Pi$ and $I\otimes B_j-\Pi=\mathcal R_j(\Pi)$ have zero trace pairing, so their product vanishes. Hence $(I\otimes B_j)\Pi=\Pi$ and tracing over factor $j$ gives $B_j^2=B_j$.

But for the two remaining labels $a,b$,
$$
 B_j=\tfrac23 I_9+3A_a\otimes I+3I\otimes A_b .
$$
If both $A_a,A_b$ vanish this is not a projection. If neither vanishes each has at least two distinct eigenvalues, so their pairwise sums take at least three distinct values. A projection has at most two. Exactly one member of each of three pairs would have to be nonzero, impossible because each index occurs twice. Thus the bound on $\operatorname{Tr}M^2$ is strict. Equation (1) gives both claimed inequalities.
