"""Numerical consistency checks only. Requires NumPy."""

import math
import numpy as np


def bloch(m, t, kmax, ntheta):
    n = len(m)
    theta = (np.arange(ntheta) + 0.5) * (math.pi / ntheta)
    s = np.roll(np.eye(n), -1, axis=0)
    phase = np.exp(1j * theta[:, None, None])
    a = np.eye(n) - 0.5 * (phase * s + phase.conj() * s.T)
    r = m**-0.5
    vals, U = np.linalg.eigh(a * r[:, None] * r[None, :])
    amps = np.abs(U.transpose(0, 2, 1).conj() @ ((m - 1) * r)) ** 2 / n
    # In (2) the exact scalar convolution is
    # t^2 * [e^(-bt) - (1+(a-b)t) e^(-at)] / ((a-b)t)^2.
    # Use a local series in the removable-singularity zone.
    at = (1 - np.cos(theta[:, None])) * t
    bt = vals * t
    y = at - bt
    near = np.abs(y) < 0.03
    main = (np.exp(-bt) - (1 + y) * np.exp(-at)) / np.where(near, 1.0, y * y)
    local = np.polynomial.polynomial.polyval(
        y * near, [1 / math.factorial(i) for i in range(2, 11)]
    )
    val = np.where(near, np.exp(-at) * local, main) * t * t
    k = np.arange(1, kmax + 1)
    return (np.sin(theta[:, None] * k).T @ (np.sin(theta) * (amps * val).sum(axis=1))) / ntheta


def direct(m, t, kmax):
    n = len(m)
    c = 1 / m.min()
    z = c * t
    nevents = math.ceil(z + 14 * math.sqrt(z) + 60)
    assert z < 600
    i = np.arange(n + 1)
    x = np.arange(-nevents, nevents + 1)
    jump = np.vstack(
        (1 / (2 * c * m[(i[:-1, None] + x[None, :]) % n]), np.full((1, len(x)), 1 / (2 * c)))
    )
    v = np.zeros_like(jump)
    v[:, nevents] = np.r_[m / n, -1]
    prob = math.exp(-z)
    accum = prob * v.sum(axis=0)
    for h in range(1, nevents + 1):
        out = jump * v
        v -= 2 * out
        v[:, 1:] += out[:, :-1]
        v[:, :-1] += out[:, 1:]
        prob *= z / h
        accum += prob * v.sum(axis=0)
    return accum @ np.maximum(abs(x[:, None]) - np.arange(1, kmax + 1), 0) ** 2


def asymptotic(m, kmax):
    n = len(m)
    q = (np.pi * 2 / n) * np.arange(1, n)
    weights = (np.abs(np.fft.fft(m - 1)[1:] / n) ** 2) / (1 - np.cos(q))
    k = np.arange(1, kmax + 1)
    return weights @ (k + np.sin(q[:, None] * k) / np.tan(q[:, None] / 2))


if __name__ == "__main__":
    samples = [
        [1, 2, 3, 2, 1],
        [2, 4, 5, 1, 2, 3],
        [1, 2, 4, 2, 1, 3, 2],
        [2, 20, 1, 5, 5],
        [1, 1.01, 0.99, 1.02, 0.98],
    ]
    errors = []
    for sample in samples:
        m = np.array(sample) / np.mean(sample)
        for t in [0.5, 3, 12, 35]:
            actual = direct(m, t, len(m) + 3)
            predicted = bloch(m, t, len(m) + 3, 512)
            errors.extend(abs(actual - predicted))
    print(
        "Bloch vs full-line Poisson recurrence,",
        len(errors),
        "values, max abs error %.3g" % max(errors),
    )
    assert max(errors) < 1e-9
    for sample in samples[:3] + [[0.0001, 1, 1, 1, 7]]:
        m = np.array(sample) / np.mean(sample)
        kmax = len(m) - 1
        target = asymptotic(m, kmax)
        err = []
        for t in [40, 400, 4000]:
            scaled = bloch(m, t, kmax, 8192) * math.sqrt(2 * math.pi * t)
            err.append(np.max(np.abs(scaled / target - 1)))
        print(
            "Asymptotic relative error at 40,400,4000:",
            " ".join("%.4g" % x for x in err),
            "for",
            sample,
        )
        assert err[-1] < 0.02
