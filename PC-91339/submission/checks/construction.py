"""Exact calibration against every degree-six monomial in four variables."""
from fractions import Fraction
from itertools import combinations, product
from math import prod


def rays():
    for size in (1, 2, 4):
        for support in combinations(range(4), size):
            for signs in product((-1, 1), repeat=size - 1):
                row = [0] * 4
                for i, sign in zip(support, (1,) + signs):
                    row[i] = sign
                yield tuple(row), size


def integral(powers):
    if any(a % 2 for a in powers):
        return Fraction(0)
    return Fraction(prod(k for a in powers for k in range(1, a, 2)), 4 * 6 * 8)


def evaluate(ray, powers):
    row, norm_squared = ray
    return Fraction(prod(x ** k for x, k in zip(row, powers)), norm_squared ** 3)


points = list(rays())
assert len(set(points)) == 24
monomials = [a for a in product(range(7), repeat=4) if sum(a) == 6]
assert len(monomials) == 84
bad_deletions = set()
for powers in monomials:
    values = [evaluate(p, powers) for p in points]
    total = sum(values)
    assert total == 24 * integral(powers)
    for i, value in enumerate(values):
        if total - value != 23 * integral(powers):
            bad_deletions.add(i)
assert len(bad_deletions) == 24
print('24 rays, 84 exact moments. Each single deletion fails at least one test.')
