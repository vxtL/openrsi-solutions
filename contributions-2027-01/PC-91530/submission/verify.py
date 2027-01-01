#!/usr/bin/env python3
"""PC-91530: exact, one-sided periodic-sink certificate for the classical Hénon map."""

import json
import re
import sys
from collections import namedtuple
from fractions import Fraction as Q

MAX_BYTES = 8 * 1024 * 1024
MAX_PERIOD = 8192
MAX_PLACES = 1200
GUARD = 32
VERTICES = ((-1330, 420), (1320, 133), (1245, -140), (-1060, -500))  # /1000, clockwise
ZERO = (0, 0)


class Inconclusive(ValueError):
    pass


def require(flag, reason):
    if not flag:
        raise Inconclusive(reason)


def reject_literal(_):
    raise Inconclusive("no floats or nonfinite values")


def short_int(s):
    require(len(s) <= 4, "oversized decimal-place count")
    return int(s)


def unique(pairs):
    doc = {}
    for k, v in pairs:
        require(k not in doc, "duplicate key")
        doc[k] = v
    return doc


def parse(data):
    require(0 < len(data) <= MAX_BYTES, "bad input size")
    doc = json.loads(
        data.decode("ascii"),
        object_pairs_hook=unique,
        parse_int=short_int,
        parse_constant=reject_literal,
        parse_float=reject_literal,
    )
    require(
        type(doc) is dict and set(doc) == {"schema", "places", "centers", "radii"},
        "expected only schema, places, centers, radii",
    )
    require(doc["schema"] == "pc91530-v1", "unknown schema")
    n = doc["places"]
    require(type(n) is int and 1 <= n <= MAX_PLACES, "bad decimal-place count")
    centers, radii = doc["centers"], doc["radii"]
    require(
        type(centers) is list
        and type(radii) is list
        and 1 <= len(centers) == len(radii) <= MAX_PERIOD,
        "bad cycle lengths",
    )
    scale = 10 ** (n + GUARD)

    def ticks(s):
        require(
            type(s) is str and len(s) <= n + 2 and re.fullmatch(r"0|-?[1-9][0-9]*", s),
            "invalid integer string",
        )
        return int(s) * 10**GUARD

    c = list(map(ticks, centers))
    r = list(map(ticks, radii))
    require(all(t > 0 for t in r), "strictly positive radii required")
    require(all(abs(x) + t <= 2 * scale for x, t in zip(c, r)), "x box outside [-2,2]")
    return c, r, scale


# All endpoints are integers in units 1/S. Intervals are closed.
def enclose(lo, hi, denom):
    return lo // denom, -((-hi) // denom)


def plus(x, y):
    return x[0] + y[0], x[1] + y[1]


def minus(x, y):
    return x[0] - y[1], x[1] - y[0]


def negative(x):
    return -x[1], -x[0]


def times(x, y, S):
    z = (x[0] * y[0], x[0] * y[1], x[1] * y[0], x[1] * y[1])
    return enclose(min(z), max(z), S)


def magnitude(x):
    return max(abs(x[0]), abs(x[1]))


# Row-major 2x2 interval matrices, acting on column vectors.
def mm(A, B, S):
    return tuple(
        plus(times(A[2 * i], B[j], S), times(A[2 * i + 1], B[2 + j], S))
        for i in range(2)
        for j in range(2)
    )


def mv(A, v, S):
    return tuple(plus(times(A[k], v[0], S), times(A[k + 1], v[1], S)) for k in (0, 2))


def adj(A):
    return A[3], negative(A[1]), negative(A[2]), A[0]


def trace(A):
    return plus(A[0], A[3])


# A block represents y_out=M y_in + v. Store z=adj(M)v independently.
Block = namedtuple("Block", "M det v z")
Tree = namedtuple("Tree", "block left right")


def join(L, R, S):
    """Apply the earlier block L, then the later block R."""
    M = mm(R.M, L.M, S)
    v = tuple(plus(x, y) for x, y in zip(mv(R.M, L.v, S), R.v))
    z = tuple(plus(times(R.det, x, S), y) for x, y in zip(L.z, mv(adj(L.M), R.z, S)))
    return Block(M, times(L.det, R.det, S), v, z)


def tree(leaves, start, stop, S):
    if stop - start == 1:
        return Tree(leaves[start], None, None)
    mid = (start + stop) // 2
    L, R = tree(leaves, start, mid, S), tree(leaves, mid, stop, S)
    return Tree(join(L.block, R.block, S), L, R)


def rotations(node, outside, S):
    """All full cyclic traversals, in starting-index order, with linear work."""
    if node.left is None:
        yield node.block if outside is None else join(node.block, outside, S)
        return
    L, R = node.left, node.right
    after_L = R.block if outside is None else join(R.block, outside, S)
    after_R = L.block if outside is None else join(outside, L.block, S)
    yield from rotations(L, after_L, S)
    yield from rotations(R, after_R, S)


def product(matrices, start, stop, S):
    if stop - start == 1:
        return matrices[start]
    mid = (start + stop) // 2
    return mm(product(matrices, mid, stop, S), product(matrices, start, mid, S), S)


def contained(c, r, S, b):
    # Check all four edge half-spaces on (x_i,b*x_{i-1}) by exact support functions.
    n, d = b.numerator, b.denominator
    for i, x in enumerate(c):
        for j, (u, v) in enumerate(VERTICES):
            u2, v2 = VERTICES[(j + 1) % 4]
            dx, dy = u2 - u, v2 - v
            center = dx * (1000 * n * c[i - 1] - v * S * d) - dy * d * (1000 * x - u * S)
            spread = 1000 * (abs(dx * n) * r[i - 1] + abs(dy) * d * r[i])
            if center + spread > 0:
                return False
    return True


def make_blocks(c, r, S, a, b):
    an, ad = a.numerator, a.denominator
    bn, bd = b.numerator, b.denominator
    coef = enclose(bn * S, bn * S, bd)
    blocks, matrices = [], []
    for i, x in enumerate(c):
        h = r[i]
        slope = enclose(-2 * an * x, -2 * an * x, ad)
        broad = enclose(-2 * an * (x + h), -2 * an * (x - h), ad)
        M = (slope, coef, (S, S), ZERO)
        matrices.append((broad, coef, (S, S), ZERO))
        # u_i=-F_i(c)-a*e_i^2, for |e_i| <= r_i. Compute before dividing.
        nominal = (
            (S - c[(i + 1) % len(c)]) * ad * bd * S + bn * c[i - 1] * ad * S - an * x * x * bd
        )
        u = enclose(nominal - an * h * h * bd, nominal, ad * bd * S)
        blocks.append(Block(M, negative(coef), (u, ZERO), (ZERO, negative(u))))
    return blocks, matrices


def jury_gap(T, det, S):
    require(-S < det[0] <= det[1] < S, "determinant not strictly inside unit interval")
    return S + det[0] - magnitude(T)


def analyze(c, r, S, a, b):
    """Low-level bounds for rational test systems. No verdict is emitted here."""
    require(a > 0 and 0 < b < 1, "unsupported diagnostic parameters")
    require(contained(c, r, S, b), "a full point box is not contained in Q")
    blocks, uncertain = make_blocks(c, r, S, a, b)
    p = len(c)
    root = tree(blocks, 0, p, S)
    denom = minus(plus((S, S), root.block.det), trace(root.block.M))
    require(denom[0] > 0 or denom[1] < 0, "linearized closing matrix may be singular")
    gap = min(abs(x) for x in denom)
    worst = 0
    count = 0
    for i, block in enumerate(rotations(root, None, S)):
        numerator = minus(block.v[0], block.z[0])
        lhs = S * magnitude(numerator)
        rhs = r[i] * gap
        require(lhs < rhs, "self-map inclusion failed at site %d" % i)
        worst = max(worst, (1000000 * lhs + rhs - 1) // rhs)
        count += 1
    require(count == p, "incomplete cyclic traversal")
    T = trace(product(uncertain, 0, p, S))
    det = root.block.det
    margin = jury_gap(T, det, S)
    return {
        "period": p,
        "image_ppm_upper": worst,
        "trace_ppm": list(enclose(T[0] * 1000000, T[1] * 1000000, S)),
        "jury_gap_ppm_lower": margin * 1000000 // S,
        "strict_jury": margin > 0,
    }


def verify(data):
    c, r, S = parse(data)
    result = analyze(c, r, S, Q(7, 5), Q(3, 10))
    require(result["strict_jury"], "strict Jury inequalities not certified")
    result["verdict"] = "CERTIFIED_SINK"
    return result


def main(argv):
    try:
        require(len(argv) == 2, "usage: python3 -I -B verify.py CERTIFICATE.json")
        with open(argv[1], "rb") as fh:
            result = verify(fh.read(MAX_BYTES + 1))
    except (ArithmeticError, OSError, ValueError, RecursionError) as exc:
        print(json.dumps({"verdict": "INCONCLUSIVE", "reason": str(exc)}))
        return 1
    print(json.dumps(result, sort_keys=True))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
