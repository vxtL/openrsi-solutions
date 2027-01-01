"""Numerical cross-checks in independent limiting models, not proofs."""

import numpy as np
from math import sqrt, exp, erfc, pi


def static_angle(U, f):
    # Constant-angle exit laws, after cancelling the common rare-event e^(-f).
    u = U * np.cos(2 * np.pi * np.arange(4096) / 4096)
    h = f - u
    w = np.exp(u)
    plus = 1 / (1 + np.exp(-h))
    minus = w * plus
    time = np.tanh(h / 2) / h
    gap = f * f * ((minus @ time) / sum(minus) - (plus @ time) / sum(plus))
    return gap / (w @ u / w.sum())


def report(label, x):
    print(label, *(round(float(t), 7) for t in x))
    if not (all(t > 0 for t in x) and abs(x[-1] - 1) < abs(x[0] - 1) and abs(x[-1] - 1) < 0.05):
        raise ArithmeticError(label)


for u in (0.3, 1, 3):
    report("91548 static orientation, U=" + str(u), [static_angle(u, f) for f in (50, 500, 5000)])
