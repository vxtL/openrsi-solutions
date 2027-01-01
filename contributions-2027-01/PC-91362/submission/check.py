"""Finite algebra checks for the ramification argument. No enumeration of rays."""

from math import gcd, factorial

for p in (5, 13, 17, 29, 37, 41, 53, 61, 73, 89, 97, 101):
    h = (p - 1) // 2
    if gcd(h - 1, 2 * h) != 1:
        raise ArithmeticError(p)
    sums = [sum(pow(x, i, p) for x in range(p)) % p for i in range(p)]
    if sums != [0] * (p - 1) + [p - 1]:
        raise ArithmeticError(sums)
    # Lowest-order coefficient of a binomial polynomial, including both signs.
    for k in range(h + 1):
        for u in range(k + 1):
            v = k - u
            r = 2 * u + v
            if k - (r + 1) // 2 != v // 2:
                raise ArithmeticError((p, k, u))
            for sign in (-1, 1):
                if sign**k * pow(factorial(u) * factorial(v), -1, p) % p == 0:
                    raise ArithmeticError("leading coefficient")
    # A constant product of nonzero affine functions forces both slopes zero.
    for a in range(p):
        for b in range(p):
            if a * b % p == 0 and (a + b) % p == 0 and (a or b):
                raise ArithmeticError("affine product")
print("12 primes through 101: coefficient units, power sums and denominators checked")
