"""Independent finite checks for the analytic proof. Uses exact rational arithmetic."""

from math import comb
from fractions import Fraction as Q


def central(m):
    return Q(comb(2 * m, m), 4**m)


def lemma(limit):
    # Clear 4**m. Expand the transformed polynomial in two ways.
    checks = 0
    for m in range(1, limit + 1):
        a = [4 ** (m - i) * comb(2 * i, i) for i in range(m + 1)]
        for h in range(m + 1):
            got = sum(
                coef * (2 * comb(i, h) - (m - i) * (comb(i, h - 1) if h else 0))
                for i, coef in enumerate(a)
            )
            claim = (
                2 * comb(2 * m, m) * (2 * m + 1)
                if h == 0
                else (
                    Q(comb(2 * m, m) * (2 * m + 1) * comb(m, h - 1), 2 * h - 1)
                    * Q(2 * (h - 1) * (m - h + 1), h * (2 * h + 1))
                )
            )
            assert got == claim and got >= 0, (m, h, got, claim)
            checks += 1
    return checks


def step_coefficients(v, order):
    # On the full line propagate a signed transition series I + M^-1 D.
    # Initial unnormalized probabilities 1+eps*v_i.
    # All coefficients through eps^2 use the common scalar 1/2**h.
    n = len(v)
    for phase in range(n):
        state = {0: (1, v[phase], 0)}
        for h in range(1, order + 1):
            nxt = {}
            for x, (a, b, c) in state.items():
                u = v[(phase + x) % n]
                jump = (a, b - u * a, c - u * b + u * u * a)
                hold = (0, 2 * u * a, 2 * u * (b - u * a))
                for y, mass in [(x - 1, jump), (x, hold), (x + 1, jump)]:
                    nxt[y] = tuple(j + r for j, r in zip(mass, nxt.get(y, (0, 0, 0))))
            state = nxt
            assert sum(a for a, _, _ in state.values()) == 2**h
            assert sum(c for _, _, c in state.values()) == 0
            yield h, state


def direct(v, order):
    first = [[0] * (order + 1) for _ in range(order + 1)]
    second = [[0] * (order + 1) for _ in range(order + 1)]
    for h, states in step_coefficients(v, order):
        for x, (_, b, c) in states.items():
            for k in range(1, abs(x)):
                weight = (abs(x) - k) ** 2
                first[h][k] += b * weight
                second[h][k] += c * weight
    assert all(b == 0 for row in first for b in row)
    return second


def modal(cosq, k, order):
    # Eq. (3) at modes with rational cosine, expanded in w=z^-2.
    # A^-1=(w/2)/(1-x*w), and r=z^-1 * sum Catalan_i*w^i/2**(2*i+1).
    cs = [Q(1), cosq]
    for _ in range(k):
        cs.append(2 * cosq * cs[-1] - cs[-2])
    eta = (cs[k - 1] - cs[k + 1]) / 2
    scale = (1 + cosq) / 2
    delta = 1 - cs[k]
    ell = 1 - cosq
    size = 1 + (order - k - 1) // 2
    B, D = Q(0), Q(0)
    y = []
    for m in range(size):
        B = scale * B + central(m)
        h = k * B / 2 + eta * D / 4 + delta * scale**m / (2 * ell)
        if m:
            h += delta * (1 + cosq) * m * scale ** (m - 1) / 4
        assert h >= 0
        y.append(h)
        D = scale * D + B
    r = [central(i) / (2 * (i + 1)) for i in range(size)]
    for _ in range(k):
        y = [sum(y[j] * r[i - j] for j in range(i + 1)) for i in range(size)]
    return y


def check(v, order=32, cosine=None):
    d = direct(v, order)
    size2 = sum(i * i for i in v)
    assert sum(v) == 0 and size2 > 0
    num = 0
    for k in range(1, order):
        f = modal(cosine, k, order) if cosine is not None else None
        for h in range(k + 1, order + 1):
            got = Q(d[h][k], size2 * 2**h)
            assert got >= 0
            if h == k + 1:
                assert got >= Q(k, 2 ** (k + 1))
            if (h - k - 1) % 2:
                assert got == 0
            elif f is not None:
                assert got == f[(h - k - 1) // 2], (v, h, k, got, f[(h - k - 1) // 2])
            num += 1
    return num


if __name__ == "__main__":
    print("Lemma coefficients through m=96:", lemma(96))
    tests = [
        ([1, -1], Q(-1)),
        ([2, -1, -1], Q(-1, 2)),
        ([1, 0, -1, 0], Q(0)),
        ([2, 1, -1, -2, -1, 1], Q(1, 2)),
    ]
    print("Direct vs modal, including parity zeros:", sum(check(v, cosine=x) for v, x in tests))
    tests = [[1, -1] + [0] * (n - 2) for n in range(5, 14)]
    tests += [[1, 1, 1, -3, 0], [-2, 3, 4, -1, 3, -7], [1, 1, 1, 1, 1, 1, -6]]
    print("Additional direct integer sign checks:", sum(check(v) for v in tests))
