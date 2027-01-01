#!/usr/bin/env python3
"""PC-91329. Certify robust GHZ ambiguity for six local settings."""

import json
import math
import re
import sys
from fractions import Fraction as Q
from itertools import combinations

LIMIT = 65536
DIM = 6
ZERO = Q(0)
ONE = Q(1)
ROOT_TWO = Q(141422, 100000)  # rational strict upper bound on sqrt(2)


class Invalid(ValueError):
    """An invalid submission or insufficient certificate."""


def require(condition, message):
    if not condition:
        raise Invalid(message)


def keys(obj, expected):
    require(type(obj) is dict and set(obj) == set(expected), "wrong object fields")


def unique(items):
    out = {}
    for key, value in items:
        require(key not in out, "duplicate key")
        out[key] = value
    return out


def reject_number(_):
    raise Invalid("only exact numbers allowed")


def as_int(s):
    require(len(s) <= 13, "integer too long")
    return int(s)


def scalar(x):
    if type(x) is int:
        require(abs(x) < 10**12, "integer out of range")
    else:
        require(
            type(x) is str and re.fullmatch(r"-?(0|[1-9][0-9]{0,11})/[1-9][0-9]{0,11}", x),
            "expected integer or signed fraction with at most 12 digits per integer",
        )
    return Q(x)


def array(x, n):
    require(type(x) is list and len(x) == n, "wrong array shape")
    return x


def parse(blob):
    require(0 < len(blob) <= LIMIT, "wrong byte length")
    doc = json.loads(
        blob.decode("ascii"),
        object_pairs_hook=unique,
        parse_int=as_int,
        parse_float=reject_number,
        parse_constant=reject_number,
    )
    keys(doc, ["schema", "axes", "axis_radius", "phase_radius", "branches"])
    require(doc["schema"] == "pc91329-v1", "unknown schema")
    delta, sigma = map(scalar, (doc["axis_radius"], doc["phase_radius"]))
    require(delta > 0 and sigma > 0, "radii must be positive")
    axes = [
        [[scalar(a) for a in array(axis, 3)] for axis in array(row, 3)]
        for row in array(doc["axes"], 6)
    ]
    require(
        all(max(map(abs, axis)) > delta for row in axes for axis in row),
        "an axis box contains the zero vector",
    )
    items = doc["branches"]
    require(type(items) is list and 1 <= len(items) <= 64, "expected 1 to 64 branches")
    branches = []
    for item in items:
        keys(item, ["center", "radius"])
        c = [scalar(x) for x in array(item["center"], DIM)]
        r = scalar(item["radius"])
        require(r > 0, "branch radius must be positive")
        branches.append((list(zip(c[::2], c[1::2])), r))
    return axes, delta, sigma, branches


# Complex quantities are pairs of rational real and imaginary parts.
def add(x, y):
    return x[0] + y[0], x[1] + y[1]


def mul(x, y):
    return x[0] * y[0] - x[1] * y[1], x[0] * y[1] + x[1] * y[0]


def scale(a, x):
    return a * x[0], a * x[1]


def norm2(z):
    return z[0] * z[0] + z[1] * z[1]


def upper(z):
    # Upward enclosure without floating point. The added unit covers truncation.
    squared = norm2(z)
    if squared == 0:
        return ZERO
    return Q(math.isqrt((squared.numerator << 96) // squared.denominator) + 1, 1 << 48)


def polynomial_product(a, b):
    out = [ZERO] * (len(a) + len(b) - 1)
    for j, x in enumerate(a):
        for k, y in enumerate(b):
            out[j + k] += x * y
    return out


def expansion(axis, z, delta):
    """Exact center value and linear coefficient, then majorants in real sup radius."""
    x, y, w = axis
    a, b = (x, y), (x, -y)
    val = add(a, mul(z, add((-2 * w, ZERO), scale(-1, mul(b, z)))))
    slope = scale(-2, add((w, ZERO), mul(b, z)))
    h, k = ROOT_TWO, upper(z)
    base = [upper(val), h * upper(slope), h * h * upper(b)]
    noise = [delta * (h + 2 * k + h * k * k), 2 * delta * h * (1 + h * k), delta * h**3]
    return val, slope, base, noise


def row_bounds(row, center, delta, sigma):
    parts = [expansion(a, z, delta) for a, z in zip(row, center)]
    values = [p[0] for p in parts]
    f = mul(mul(values[0], values[1]), values[2])[0]
    jac = []
    for j in range(3):
        w = mul(parts[j][1], mul(values[(j + 1) % 3], values[(j + 2) % 3]))
        jac.extend([w[0], -w[1]])

    # Bound the remainder after removing the exact unperturbed affine terms.
    nominal, full = [ONE], [ONE + sigma]
    for _, _, base, noise in parts:
        nominal = polynomial_product(nominal, base)
        full = polynomial_product(full, [a + b for a, b in zip(base, noise)])
    full[0] -= nominal[0]
    full[1] -= nominal[1]
    return f, jac, full


def invert(rows):
    n = len(rows)
    work = [list(row) + [Q(i == j) for j in range(n)] for i, row in enumerate(rows)]
    for i in range(n):
        k = next((j for j in range(i, n) if work[j][i]), None)
        require(k is not None, "singular center Jacobian")
        work[i], work[k] = work[k], work[i]
        pivot = work[i][i]
        work[i] = [x / pivot for x in work[i]]
        for j in range(n):
            if j != i:
                factor = work[j][i]
                work[j] = [x - factor * y for x, y in zip(work[j], work[i])]
    return [row[n:] for row in work]


def branch_bounds(axes, delta, sigma, center, radius):
    f, jac, remainders = zip(*(row_bounds(row, center, delta, sigma) for row in axes))
    inv = invert(jac)
    # Remainder polynomial and derivative bound the displacement and Lipschitz factor.
    rem = [sum(x * radius**k for k, x in enumerate(b)) for b in remainders]
    lip = [sum(k * b[k] * radius ** (k - 1) for k in range(1, len(b))) for b in remainders]
    ratio = max(
        (abs(sum(t * v for t, v in zip(row, f))) + sum(abs(t) * v for t, v in zip(row, rem)))
        / radius
        for row in inv
    )
    factor = max(sum(abs(t) * v for t, v in zip(row, lip)) for row in inv)
    return ratio, factor


def distinct(branches):
    """Exclude equality of product lines, including simultaneous exchange."""
    for (c, r), (d, s) in combinations(branches, 2):
        require(
            any(abs(x - y) > r + s for u, v in zip(c, d) for x, y in zip(u, v)),
            "branch boxes not separated",
        )
    for i, (c, r) in enumerate(branches):
        for d, s in branches[i:]:

            def separated(u, v):
                w = add((ONE, ZERO), mul((u[0], -u[1]), v))
                e = ROOT_TWO * (s * upper(u) + r * upper(v)) + ROOT_TWO**2 * r * s
                return norm2(w) > e * e

            require(any(separated(u, v) for u, v in zip(c, d)), "antipodal overlap not excluded")


def ceiling_millionths(x):
    return -((-x.numerator * 1000000) // x.denominator)


def verify(blob):
    axes, delta, sigma, branches = parse(blob)
    distinct(branches)
    bounds = []
    for i, (center, radius) in enumerate(branches):
        ratio, factor = branch_bounds(axes, delta, sigma, center, radius)
        require(ratio < 1, "branch %d: self-map test failed" % i)
        require(factor < 1, "branch %d: contraction test failed" % i)
        bounds.append(
            {
                "image_ratio_ppm_upper": ceiling_millionths(ratio),
                "lipschitz_ppm_upper": ceiling_millionths(factor),
            }
        )
    return {
        "verdict": "CERTIFIED_AMBIGUOUS_BOX",
        "axis_radius": str(delta),
        "phase_radius": str(sigma),
        "branch_count": len(branches),
        "bounds": bounds,
    }


def main(argv):
    try:
        require(len(argv) == 2, "usage: python3 -I -B verify.py CERTIFICATE.json")
        with open(argv[1], "rb") as fh:
            result = verify(fh.read(LIMIT + 1))
    except (OSError, ArithmeticError, ValueError, RecursionError) as exc:
        print(json.dumps({"verdict": "INCONCLUSIVE", "reason": str(exc)}))
        return 1
    print(json.dumps(result, sort_keys=True))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
