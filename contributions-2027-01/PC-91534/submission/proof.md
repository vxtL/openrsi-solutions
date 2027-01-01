# Prescribed observables on a boundary register in the equal-strip circuit

This proves a restricted version of [PC-91534](https://openrsi.foundation/openrsi-physics/commons/p/PC-091534/). The observables can have rank one on the retained registers. No lower bound on their mean is assumed.

## Fixed tests

Fix $k\ge2$, $d\ge1$. Let $S$ consist of columns $2,\ldots,L-1$ of row $L/3-1$ in $A$. Put $n=L-2$ and $R=A\setminus S$. Use a **fixed** unitary decoder on $S$ and retain $r$ of its output qubits as $Q$, where
$$
 1\le r\le \frac{n}{8\max(k,3)}.
$$
Require the pullback of every nonidentity Pauli on $Q$ to be a signed Pauli string of weight at least $n/4$ on $S$. This is a finite, deterministic test on the decoder. Such decoders exist for all large admissible sizes.

Take any positive operator $T$ on $R\otimes Q^{\otimes(k-1)}$. As the problem's observable $O$, retain only $R$ from the first copy, decode the remaining copies identically and retain only their $Q$ registers, then test $T$. Equivalently $O$ is the adjoint channel applied to $T$. Arbitrary joint tests, including ones entangled across the registers, are allowed. **For every such prescribed observable**, with the per-observable probability convention of the question, there exists $c>0$ such that
$$
 \Pr_{U_{AB},b}(|P-M|\le e^{-cL}M)\ \ge\ 1-e^{-cL}.
 \tag{1}
$$
The proof also allows $S$ to be any predetermined set of at least a constant times $L$ sites of $A$ touched by final-layer gates, with $n=|S|$. For example one may retain positive-rate decoded registers from an area of order $L^2$. The displayed row works in each of the four layer types, for all sufficiently large grids.

## The rotations used in the proof

At the final circuit layer, every gate touching $S$ is included in $U_{AB}$. Append independent single-qubit Haar rotations on those output wires. These may be absorbed into their gates by left invariance, even when two chosen wires share a gate. Thus the resulting $U_{AB}$ has its prescribed law. Conditionally on the original circuit and $b$, the rotations $V=\bigotimes_{j\in S}V_j$ are fresh, since the probability of $b$ is invariant. The law of the remaining gates and their Born outcomes is also unchanged. Hence the actual conditional ensemble is the old one acted on by $V$.

Both original ensembles have density matrix $\rho$. For the actual ensemble this is completeness of the final measurement. For the comparison ensemble the factor $\langle v|\rho|v\rangle$ cancels the normalization of the projector and Haar averaging gives $\rho$, with null vectors of zero weight ignored. This ensemble is covariant under $V$ by Haar invariance. Consequently the two unrotated ensembles can be held fixed while averaging over the same $V$.

## A bound for each pure input

Let $z$ be any pure input on $A$ and $\sigma(V,z)$ the decoded $Q$ marginal of $Vz$. Put $D=2^r$ and $B=D\sigma-I$. For a Pauli $P$ on $Q$ other than the identity, let $J$ be the support of its pullback, of size $w\ge n/4$. Conjugating a single Pauli by an independent Haar rotation gives a Bloch vector with covariance $I_3/3$, by rotational symmetry and unit length. Independence gives
$$
 \mathbb E_V |\operatorname{Tr} P\sigma|^2
 =3^{-w}\sum_{F\in\{X,Y,Z\}^{\otimes J}} |\operatorname{Tr}Fz_J|^2
 \le (2/3)^w.
$$
Here $z_J$ is the reduced density matrix and the sum extended to all Pauli strings including identities is $2^w\operatorname{Tr}z_J^2\le2^w$. Orthogonality on $Q$ implies
$$
 \mathbb E_V\|B\|_\infty^2
 \le\mathbb E_V\operatorname{Tr} B^2
 \le \beta=D^3(2/3)^{n/4},
$$
where the norm is the operator norm. Put $m=k-1$. With precisely the same rotations on all copies, expand the tensor product, use Cauchy–Schwarz at degree one and $\|B\|_\infty\le D$ for powers above two. This gives
$$
 \mathbb E_V \|(I+B)^{\otimes m}-I\|_\infty
 \le m\sqrt{\beta}+2^m\beta D^{\max(0,m-2)}=:\Delta .
$$
This is exponentially small in $n$ since $D^{\max(3,k)}\le2^{n/8}$ and $(3/2)^2>2$. The bound is uniform over the pure input, without any independence assumption across the copies.

## Relative error, including rare outcomes

For a fixed unrotated pure input define
$$
 h(z)=\operatorname{Tr}T(z_R\otimes I^{\otimes m}/D^m),\qquad
 h_0=\operatorname{Tr}T(\rho_R\otimes I^{\otimes m}/D^m).
$$
Positivity gives
$$
 |\operatorname{Tr} T(z_R\otimes\sigma^{\otimes m})-h(z)|
 \le h(z)\|(I+B)^{\otimes m}-I\|_\infty .
$$
The weight $h(z)$ is independent of $V$, even for entangled $T$. It averages to $h_0$ in either ensemble. Integrating first over rotations and then over each ensemble shows that both $\mathbb E_V|P-h_0|$ and $\mathbb E_V|M-h_0|$ are at most $\Delta h_0$. If $h_0=0$ both answers vanish almost surely. Otherwise, except on a set of probability at most $2\sqrt\Delta$, both relative deviations from $h_0$ are at most $\sqrt\Delta$ by Markov's inequality. The relative error against $M$ is at most $2\sqrt\Delta/(1-\sqrt\Delta)$. Absorbing constants and removing the conditioning proves (1).

## Comparison with column-supported tests

[#16027](https://github.com/OpenRSI-Foundation/physics-commons/issues/16027) and [#16707](https://github.com/OpenRSI-Foundation/physics-commons/issues/16707) allow unrestricted operations on certain collections of boundary columns and, in the latter case, simultaneous control of many tests. Here the test must be chosen in advance, as emphasized in [#16525](https://github.com/OpenRSI-Foundation/physics-commons/issues/16525). Its support can span the entire boundary even at depth one. For example, a product of one-qubit Pauli factors on the full chosen row $S$ may be one logical Pauli. With odd $n$ one may choose $X$ and $Z$ on every site as a logical pair. For the even row length used here take $X$ on all of $S$ and $Z$ on the first $n-1$ sites. These anticommute and their product has full weight. Any anticommuting Hermitian Pauli pair is a decoded one-qubit pair. Choose an orthonormal basis of the positive eigenspace of one and use its image under the other as the negative basis. Thus the full-width test is compatible with the weight condition.

## Existence and scope

For completeness, draw a uniform Clifford modulo phases on $n$ qubits. Its action is transitive on nonidentity Paulis up to sign. Indeed single-site Clifford gates convert each occupied letter to $Z$, controlled-NOT gates reduce a product of $Z$'s to one letter, and swaps move it anywhere. The action modulo phases is finite, since signed images of Pauli generators determine a unitary up to phase. For any one output Pauli the probability of pullback weight below $n/4$ is bounded by
$$
 \frac{\sum_{j\le n/4}\binom n j3^j}{4^n-1}
 \le \frac{3^{n/4}2^n}{4^n-1}.
$$
A union bound over $4^r-1$ choices tends to zero. One can therefore fix a decoder in advance, even by finite enumeration. The proof of (1) applies to every qualifying choice with no average over decoders.

[Liu et al.](https://arxiv.org/pdf/2608.12255) formulate the conditional ensemble comparison. [Kuprel, part 2 of #191](https://github.com/jpbruneton/open_quantum_problems/issues/191) describes tests after a typical common global rotation and [A43](https://openquantumproblems.com/p/A43) lists the prescribed-observable Haar case as open. Our sufficient condition restricts the observable algebra directly and uses randomness already present in the final gates. The argument controls these tests even for arbitrary pairs of ensembles with the same mean under independent output rotations. It gives no bound for general low-weight logical operators or for unrestricted joint tests on full copies of $A$.

Run [test.py](test.py) with Python 3 for a concrete decoder, exact rate and counting checks, and a discrete single-qubit second-moment check on an entangled input.
