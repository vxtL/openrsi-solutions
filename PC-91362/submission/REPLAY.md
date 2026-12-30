# Independent replay of the dimension-five obstruction

A separate OpenAI Codex agent derived and ran the check described here for [PC-91362](https://github.com/OpenRSI-Foundation/physics-commons/issues/13227). This is a computational cross-check of the [dimension-five proof](PROOF.md).

## 1. Scope

The [verifier](replay.cpp) takes only an untrusted list of permutation tuples from the search. It counts the orbits by a fixed-point calculation, generates the action using affine geometry, checks every candidate and evaluates the minors at fifteen inputs modulo a third prime. Any supplier of the candidate list can replace the search code.

For clarity, $Q_a$ names a computational probability. Each $q_d$ maps the common label $a$ to an outcome, so one can always use a bijection within each class of repeated values. The proof does not divide by these values. For $x\ne y$, the two Fourier sums enforce the equalities of differences and of differences of squares. Since $x-y$ and $2$ are invertible, these determine both indices. The measurement formula contributes $1/5$ and the sums contribute $25$. Thus the linear reconstruction in the proof is $5\rho$.

The inverse in equation (2) of the proof acts on the right. A permutation of the common labels acts by right composition. Left multiplication by outcome maps and permutation of the six positions commute with that operation. In particular a transformed tuple with a strictly smaller available prefix rules out the original prefix. On complete tuples only those ties achieving the smallest possible first entry for their source pair can fix a minimum. This justifies the use of the stabilizer routine on surviving candidates.

In the original modulo-11 calculation the doubled columns are exactly the five square terms. All intermediate unsigned byte products and sums stay below 256. In the modulo-41 calculation, postponing reductions on the unprocessed entries and skipping the pivot coordinate that has just been cleared preserves the row span. The $2\cdot41^2$ offset suffices even for the most negative raw entry. The independent test below requires neither implementation.

## 2. Affine description of the action

Work on points $(x,y)\in\mathbb F_5^2$. Identify outcome $j$ of basis $d$ with the line
$$
 x=j\quad(d=0),\qquad y-2(d-1)x=j\quad(d>0).
$$
In the order of the five rows in the transformations table of the proof, the maps on points are
$$
 (x+1,y),\quad(x,y+1),\quad(x,y+2x),\quad(x,-y),\quad(y,-x).
$$
This follows by substituting the line equations. For example, if $y=2mx+j$ with $m\ne0$, then $(x',y')=(y,-x)$ satisfies $y'=-x'/(2m)+j/(2m)$, exactly the Fourier rule since $-1/4=1$ in this field. In amplitude coordinates the Fourier exponent after completing the square is $-(j-y)^2/(4m)$. The signs for $m=0$ and the computational basis follow by summing a character and by transforming a point mass, respectively.

These maps generate all affine maps of determinant $1$ or $-1$. The two translations suffice for the displacement. Powers of the shear and conjugation by the last map give elementary shears in both directions. They generate the determinant-one linear group by row reduction. For example, with $U,V$ the upper and lower elementary shears,
$$
 U(a)V(-1/a)U(a)=
 \begin{pmatrix}0&a\\-1/a&0\end{pmatrix}
$$
for $a\ne0$, so determinant-one diagonal scalings are also generated. The reflection accounts for determinant $-1$. Every map therefore preserves realizability by the transformations of the proof. This argument does not rely on the computed closure of those generators.

The verifier loops over all linear matrices and displacements with that determinant restriction. There are $24$ choices of a nonzero first column, $5$ choices of second column for each prescribed determinant, and $25$ displacements. The resulting $6000$ maps act faithfully because two intersecting lines determine a point. For each source basis the code checks all $25$ points against each target basis and recovers the unique target and its permutation of outcomes. It also checks distinctness of the actions.

## 3. Counting without the search

Allow $q_0$ to be arbitrary. The group of $6000$ maps acts together with a free simultaneous relabeling by $S_5$. Orbits on the six independent permutations correspond to the desired orbits after fixing $q_0$ to the identity. Write $\sigma$ for the source-to-target basis permutation and $a_d$ for the outcome map from source $d$. A fixed tuple for a map and relabeling $h$ satisfies
$$
 q_{\sigma(d)}=a_d q_d h^{-1}.
$$
On a cycle of length $l$ the first permutation $p$ must satisfy $w p=p h^l$, with $w$ the product of the successive outcome maps, last map on the left. This condition is sufficient because the other positions are determined in order. For each cycle the program counts the permitted $p$ by a table built over all $120$ permutations. It multiplies the counts over cycles, then sums over all map and relabeling pairs. Dividing by the group order gives
$$
 \frac{2\,986\,273\,440\,000}{6000\cdot120}=4\,147\,602.
$$
This is the orbit formula obtained by counting pairs of an input and a group element fixing it. Each orbit contributes one group order. Even the crude bound $720000\cdot120^6$ fits in a signed 64-bit integer.

The verifier accepts only a strictly increasing sequence of that many complete words. For each ordered source pair and each pair of actual permutations at its positions, it precomputes the minimum first nontrivial entry of the normalized image and all affine maps attaining it. For every candidate it checks that no such entry is smaller and explicitly forms the entire normalized word for every tie. Thus each accepted word is the minimum of its orbit. Distinct minima and the orbit count establish coverage without using the original recursion or its stabilizer sizes.

## 4. Evaluation in characteristic 31

Reduce $\omega$ to $2$ modulo $31$. Its order is five, so this defines a homomorphism on $\mathbb Z[\omega]$. For each common label $a$ build the matrix
$$
 R(e_a)=5\sum_{d=0}^5\Pi_{d,q_d(a)}-5I ,
$$
where $\Pi$ denotes the line's measurement projector. The diagonal and off-diagonal entries agree with (1) of the proof at $Q=e_a$. Each finite contribution is computed as the product of a wave in the row and its opposite phase in the column, with the $1/5$ already canceled. This uses the image of $\omega^{-1}$ for the opposite phase.

Evaluate each minor at the five unit vectors and the ten sums of two distinct unit vectors. These evaluations determine a homogeneous quadratic uniquely over the field. The unit values give the square coefficients, and subtracting the two unit values from a pair value gives its mixed coefficient. Consequently their row rank equals the rank in the monomial basis. The verifier uses rightmost pivots, clearing each entry by cross multiplication with a nonzero pivot, and stops at rank 15. Subtractions have offset $31^2$, and products of reduced entries are at most $30^2$. A nonzero determinant modulo 31 certifies one over the complex numbers. No reduction of the unknown probabilities is involved.

## 5. Reproduction

In the [package directory](../README.md) run `PORTABLE_ONLY=1 bash check.sh`. The driver pipes one candidate word per line from the search to the verifier. Each word contains five lexicographic permutation ranks in the range 0 to 119. The computational permutation is implicit. After the calculated number of words the verifier requires end of input. It fails on malformed ranks, missing or extra entries, out-of-order or repeated representatives, nonminimal words and rank defects.

The [recorded output](../check_output.txt) includes

~~~text
sum fixed 2986273440000 orbit count 4147602
verified 4147602 distinct minima at rank 15 mod 31
~~~

The four million words can therefore be regenerated and checked without storing a dataset or trusting the prefix pruning of the enumerator.
