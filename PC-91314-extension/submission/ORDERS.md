# Interval certificates for the shortest flat-center solenoid

This directory verifies orders $129$ through $224$ and the two isolated orders $256,320$. Order $128$ is checked again to establish interlacing across the join with [the earlier submission](https://github.com/OpenRSI-Foundation/physics-commons/issues/13488). The problem is [PC-91314](https://github.com/OpenRSI-Foundation/physics-commons/issues/12114). OpenAI Codex and subagents assisted with the computations, writing and review.

## Reproduce the checks

Use Python 3.12 with python-flint 0.9.0. The recorded run used Python 3.12.14. From this directory run

    python3 -m pip install python-flint==0.9.0
    python3 -B verify.py --jobs 2

The default is one worker. For a shorter test supply a list of orders, for example

    python3 -B verify.py 128 129

[verify.py](verify.py) reads only [centers.json](centers.json) as data. It recomputes the interval tests and checks interlacing between every pair of consecutive orders supplied. It exits with an exception if a required inequality is indeterminate or fails. [output.txt](output.txt) contains the recorded rows, ordered by $n$, and aggregate counts for the full set. The rows were run in batches and the interlacing comparisons were also run across the full list. The last displayed digits of enclosures can depend on the software build.

## 1. Coordinates and equations

Take $K(x)=(1+x^2)^{-3/2}$ and $t=(1+x^2)^{-1}$. For each order the first $k=\lfloor(n+1)/2\rfloor$ entries are the increasing free $t_i$. Append the fixed $t=1$ for even $n$. The remaining entries are the folded weights $w_i$ in the same order. The physical winding puts mass $w_i/(2t_i^{3/2})$ at each of $\pm\sqrt{1/t_i-1}$, or $w_i$ at zero for the fixed node.

Put $u=\sqrt{t(1-t)}$. The even coefficients of
$$
 (1-2uz+tz^2)^{-3/2}=\sum_{m\ge0} A_m z^m
$$
are $b_j(t)=A_{2j}=K^{(2j)}(x)/((2j)!K(x))$. The system $F=0$ comprises $\sum_i w_i b_j(t_i)-\mathbf1_{j=0}=0$ for $0\le j\le n$. The odd derivatives vanish by symmetry. The enclosed domain has positive weights and all free nodes strictly ordered in $(0,1)$.

The decimal centers are untrusted numerical starting points. They come from the search using the angular initialization of [Zhang and Cui](https://github.com/DelicateNorman/short-positive-solenoid/blob/5ae0290e63d85cac99ea0c7f99ee2b5637f1d559/finder.py). No assumption on the convergence of that search is needed. The code takes a binary midpoint of each decimal at $18n+400$ bits for a point $z_0$ and verifies a box around that point of radius $d=10^{-p}$ in each free variable. The integer $p$ is 248 for $n=128,129$ and the Python rounding of $2.55n$ thereafter. Every test encloses the data needed for this box.

## 2. Two coefficient recurrences

The function `taylor` evaluates all $b_j,b'_j$ at one center in a single pass. Logarithmic differentiation gives
$$
 m A_m=(2m+1)u A_{m-1}-(m+1)tA_{m-2}.
$$
Store the odd coefficients as $A_{2j+1}=u\,o_j$ with $o_0=3$. In an even step replace $u^2$ by $t(1-t)$ and in the odd step cancel $u$ symbolically. Differentiating these polynomial updates gives the derivatives in the code, including at $t=1$.

To recover the polynomial coefficients define $Y_l(s)=[v^l]\,(1-2sv+v^2)^{-3/2}$. Then $b_j=t^jY_{2j}(\sqrt{1-t})$. Direct differentiation of this generating function shows
$$
 (1-s^2)Y_l''-4sY_l'+l(l+3)Y_l=0 .
$$
Thus $p_j(t)=Y_{2j}(\sqrt{1-t})$ is a polynomial with $p_j(0)=(2j+1)(j+1)$ and
$$
 4t(1-t)p_j''+(8-10t)p_j'+2j(2j+3)p_j=0 .
$$
This gives the consecutive coefficient ratio $-(j-h)(2j+3+2h)/(2(h+1)(h+2))$ in `polynomial` from degree $h$ to degree $h+1$.

For $|s|\le1$ factor the generating denominator into the two complex conjugate unit phases. The triangle inequality on the binomial expansion gives $|Y_{2j}(s)|\le Y_{2j}(1)=(2j+1)(j+1)$. To bound two derivatives cheaply, a degree $m$ polynomial on $[0,1]$ with supremum norm $B$ has a shifted Chebyshev expansion with coefficients bounded by $2B$, by cosine orthogonality. For degree $l$ its basis term has derivative bounded by $2l^2$ since $|\sin(l\theta)|\le l|\sin\theta|$. Summing gives $4(m+1)^3B$ for one derivative. Apply this twice with $m=2n$ to obtain a common bound
$$
 \max(\|b'_j\|_\infty,\|b''_j\|_\infty)\le 16(2n+1)^7(n+1).
$$
This lets the code enclose every Jacobian entry without evaluating a high-degree polynomial on an interval. It expands each central value and slope by $d$ times that bound. For position columns it multiplies the expanded slopes by the corresponding weight intervals.

## 3. Contraction and the dual certificate

Let $J$ enclose this Jacobian throughout the box and let $C$ be a point approximation of the inverse computed from the midpoint matrix. All norms here use the vector maximum norm and induced maximum absolute row sum. The code bounds
$$
 \|I-CJ\|_\infty\le\rho<1/4,\qquad \|CF(z_0)\|_\infty\le e<d/2.
$$
Consequently $z\mapsto z-CF(z)$ contracts the box into itself. The first test implies that $C$ and every true Jacobian are invertible, so a fixed point solves $F=0$. At the root let $J_*$ be the exact Jacobian. In any column $a$ the difference $J_*^{-1}-C$ has maximum absolute entry at most $\rho\|C_{:a}\|_\infty/(1-\rho)$ by the geometric series for $(CJ_*)^{-1}$.

Let $v$ be the negative first row of $J_*^{-1}$ and $q=\sum_{j=0}^n v_j b_j$. Multiplying the mass columns by $v$ gives $q(t_i)=0$ at every folded node. The weighted sum gives $v_0=0$ exactly. The position columns give $q'(t_i)=0$ for $2\le i\le k$ and $w_1q'(t_1)=-1$. Hence $q$ is exactly divisible by $tD$ where
$$
 D(t)=(1-t/t_1)\prod_{i=2}^k(1-t/t_i)^2
       \begin{cases}1-t& n\ \text{even},\\1& n\ \text{odd}.\end{cases}
$$
Polynomial division with ball coefficients encloses $R=q/(tD)$ because the leading denominator coefficient excludes zero. The proof of exact divisibility comes from those equations. The program checks $v_j>0$ for $j>0$ and certifies strict positivity of all $n$ coefficients of $R$, giving $q\le0$ on $[t_1,1]$ with zeros only at the folded nodes. The support and uniqueness argument is given in the accompanying proof.

## 4. Reading the numerical results

Each line contains the order, the half-length $\sqrt{1/t_1-1}$, the bound $\rho$, the ratio $e/d$ and a rounded enclosure of a lower endpoint for
$$
 \min_{1\le j\le n-2}\left(1-\frac{r_{j-1}r_{j+1}}{r_j^2}\right),\qquad R=\sum_j r_j t^j .
$$
Strict positivity of this minimum proves strict log concavity. The interlacing check constructs physical locations in decreasing order from the enclosed nodes and verifies $x^{(n)}_i>x^{(n-1)}_i>x^{(n)}_{i+1}$ for $1\le i\le n$ across $129\le n\le224$. No interlacing claim bridges skipped orders. All statements pertain only to the listed orders.
