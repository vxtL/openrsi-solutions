#!/usr/bin/env python3
"""Finite certificate for the threshold ordering in PC-91480.
Run with CPython and python-flint 0.9.0. No floating-point input is used.
"""

from flint import arb, ctx, arb_poly

ctx.prec = 448
L, N = 72, 100
one, zero = arb(1), arb(0)
gamma = arb.const_euler()
zeta2 = arb.pi() ** 2 / 6
H, H2, fact = [zero], [zero], [one]
for n in range(1, 2 * N + 3):
    H.append(H[-1] + one / n)
    H2.append(H2[-1] + one / (n * n))
    fact.append(fact[-1] * n)
# ell^1 norm of monomial coefficients of P_l is at most 3^l.
assert 3**L * 2 ** (N + 2) / fact[N + 1] < arb("1e-80")
F = [one - arb(2).log()]
for j in range(1, L + 1):
    F.append(one / (j + 1) - F[-1])
P = [[one], [zero, one]]
for l in range(1, L):
    P.append(
        [
            ((2 * l + 1) * x - l * y) / (l + 1)
            for x, y in zip([zero] + P[l], P[l - 1] + [zero, zero])
        ]
    )

# Precompute coefficients of the product integral and convolution integral.
pairs = []
for i in range(N + 1):
    for j in range(i + 1):
        n = i + j + 1
        e = one / n
        beta = fact[i] * fact[j] / fact[n]
        x, y = H[i] - H[n], H[j] - H[n]
        pairs.append((i, j, n, e, beta, x, y, x * y - zeta2 + H2[n]))


def polynomial(l):
    p = P[l]
    # Integral of M_l^2 over the positive half-line.
    J = sum(p[i] * p[j] * (F[i] + F[j]) / (i + j + 3) for i in range(l + 1) for j in range(l + 1))
    sign = (-1) ** l
    c, d = [], []
    for i in range(N + 1):
        v = sum((p[j] / (j + 1 - i) for j in range(l + 1) if j + 1 != i), zero)
        u = p[i - 1] if 1 <= i <= l + 1 else zero
        c.append((v + u * (H[i] - gamma)) * (-1) ** i / fact[i])
        d.append(-u * (-1) ** i / fact[i])
    # Columns are for 1, log a, (log a)^2.
    A, B, C = [[zero] * (2 * N + 2) for _ in range(3)]
    A[0] = -sign * J
    for i, j, n, e, beta, x, y, q in pairs:
        cc, dc, cd, dd = c[i] * c[j], d[i] * c[j], c[i] * d[j], d[i] * d[j]
        m = 1 if i == j else 2
        A[n] += m * (
            beta * (cc + dc * x + cd * y + dd * q)
            + sign * e * (cc - (dc + cd) * e + 2 * dd * e**2)
        )
        B[n] += m * (beta * (dc + cd + dd * (x + y)) + sign * e * (dc + cd - 2 * dd * e))
        C[n] += m * (beta + sign * e) * dd
    mult = one * l * (l - 1) * (2 * l + 1) / 4
    return tuple(arb_poly(v) * mult for v in (A, B, C))


def verify_grid():
    xs = [one * j / 200 for j in range(160, 337)]
    ys = [x.log() for x in xs]
    sums = [zero] * len(xs)
    low = one
    tests = 0
    for l in range(2, L + 1):
        A, B, C = polynomial(l)
        for i, (x, y) in enumerate(zip(xs, ys)):
            sums[i] += A(x) + y * (B(x) + y * C(x))
            assert sums[i] > one * 68 / 10000, (l, i, sums[i])
            low = low.min(sums[i])
            tests += 1
    print("prefix checks:", tests)
    print("grid minimum prior to analytic truncation allowance:", low.str(18))


def verify_tail():
    # Coefficients of exp(2t) H_4(t) from t^{-7} to t^3, scaled by 16.
    p = [496125, 992250, 970650, 618300, 288378, 105156, 31332, 7896, 1744, 192, 192]

    def upper(x, y):
        return sum(u * (x if i < 7 else y) ** (i - 7) for i, u in enumerate(p)) / 16

    a, b = one * 4 / 5, one * 42 / 25
    lam = arb((L + 1) * (L + 2))
    tail1 = zero
    for j in range(1, 17):
        z = one * j / 16
        tail1 += (b * (1 + b) * upper(a * (1 - z * z / 2), b) / 2).sqrt()
    tail1 *= (-a).exp() / (16 * lam * lam.sqrt())
    # For t >= 4/5, H_4(t) <= 10^6 (1+t^3) exp(-2t).
    assert upper(a, one) < 10**6
    tail2 = 10**6 * (one / 2 + one * 6 / 16) / (2 * lam**3)
    assert tail1 + tail2 < one * 34 / 10000
    print("tail upper bound:", (tail1 + tail2).str(18))


if __name__ == "__main__":
    verify_tail()
    verify_grid()
