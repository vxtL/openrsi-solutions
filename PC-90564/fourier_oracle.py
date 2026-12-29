"""Independent test oracle for the original sum over all 625 Weyl operators.

All arithmetic uses powers of t = exp(2*pi*i/20). Intermediate polynomials
are cyclic arrays of length 20. Only final comparisons use Phi_20.
No imports from the verifier. Inputs here are trusted test fixtures.
"""
from collections import Counter
from itertools import product


G = tuple(product(range(5), repeat=2))


def polynomial(terms):
    y = [0] * 20
    for exponent, value in terms:
        y[exponent % 20] += value
    return y


def multiply(u, v, conjugate_second=False):
    out = [0] * 20
    for i, a in enumerate(u):
        if a:
            for j, b in enumerate(v):
                if b:
                    k = i-j if conjugate_second else i+j
                    out[k % 20] += a*b
    return out


def reduce20(coefficients):
    # Factor out Phi_20(t) = t^8 - t^6 + t^4 - t^2 + 1.
    p = list(coefficients)
    for n in range(19, 7, -1):
        p[n-2] += p[n]
        p[n-4] -= p[n]
        p[n-6] += p[n]
        p[n-8] -= p[n]
    return tuple(p[:8])


def real_pair(a, b):
    return polynomial([(0, a), (4, b), (16, b)])


def evaluate(certificate):
    step = {"gaussian": 5, "cyclotomic5": 4}[certificate["ring"]]
    z = {point: polynomial((step*i, v) for i, v in enumerate(coeffs))
         for point, coeffs in zip(G, certificate["amplitudes"])}
    norm = [0] * 20
    for v in z.values():
        for i, c in enumerate(multiply(v, v, True)):
            norm[i] += c
    second, fourth = [0] * 20, [0] * 20
    histogram = Counter()
    for u, v in G:
        terms = {(i, j): multiply(z[i, j], z[(i+u) % 5, (j+v) % 5], True)
                 for i, j in G}
        for p, q in G:
            overlap = [0] * 20
            for (i, j), coeffs in terms.items():
                shift = 4 * (i*p + j*q)
                for n, value in enumerate(coeffs):
                    overlap[(n+shift) % 20] += value
            modulus = multiply(overlap, overlap, True)
            histogram[reduce20(modulus)] += 1
            power = multiply(modulus, modulus)
            for i in range(20):
                second[i] += modulus[i]
                fourth[i] += power[i]
    return norm, second, fourth, histogram
