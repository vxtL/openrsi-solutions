#!/usr/bin/env python3
"""Offline strict-counterexample checker for PC-90564. See README.md."""
import json
import math
import os
import stat
import sys


MAX_BYTES = 16384
MAX_DIGITS = 64
RINGS = {"gaussian": 2, "cyclotomic5": 4}
SCHEMA = "pc90564/v1"
EXIT_CODES = {"STRICT_COUNTEREXAMPLE": 0, "EQUALITY": 1, "ABOVE": 1,
              "INVALID": 2, "OUT_OF_SCOPE": 3, "INTERNAL_ERROR": 4}


class Invalid(ValueError):
    """Malformed certificate."""


class Unsupported(ValueError):
    """Outside the accepted resource limits or representation."""


def read_file(path):
    # Open once and inspect the same descriptor that we will read.
    flags = os.O_RDONLY | getattr(os, "O_NONBLOCK", 0) | getattr(os, "O_BINARY", 0)
    fd = os.open(path, flags)
    try:
        info = os.fstat(fd)
        if not stat.S_ISREG(info.st_mode):
            raise Invalid("Expected a regular file.")
        if info.st_size > MAX_BYTES:
            raise Unsupported("File exceeds the byte limit.")
        with os.fdopen(fd, "rb", closefd=False) as stream:
            return stream.read(MAX_BYTES + 1)
    finally:
        os.close(fd)


def unique_keys(items):
    obj = {}
    for key, val in items:
        if key in obj:
            raise Invalid("Duplicate object key.")
        obj[key] = val
    return obj


def integer(token):
    if len(token.lstrip("-")) > MAX_DIGITS:
        raise Unsupported("Integer exceeds the decimal digit limit.")
    return int(token)


def reject_number(_):
    raise Invalid("Only JSON integer literals are accepted.")


def parse(data):
    if len(data) > MAX_BYTES:
        raise Unsupported("File exceeds the byte limit.")
    try:
        obj = json.loads(data.decode("utf-8"), object_pairs_hook=unique_keys,
                         parse_int=integer, parse_float=reject_number,
                         parse_constant=reject_number)
    except (UnicodeDecodeError, json.JSONDecodeError, RecursionError) as exc:
        raise Invalid("Expected one UTF-8 JSON object of bounded depth.") from exc
    if type(obj) is not dict or set(obj) != {"schema", "ring", "amplitudes"}:
        raise Invalid("Expected exactly schema, ring, amplitudes.")
    ring, values = obj["ring"], obj["amplitudes"]
    if type(obj["schema"]) is not str or type(ring) is not str:
        raise Invalid("Schema and ring must be strings.")
    if obj["schema"] != SCHEMA or ring not in RINGS:
        raise Unsupported("Unrecognized schema or coefficient ring.")
    if type(values) is not list or len(values) != 25:
        raise Invalid("Expected exactly 25 amplitudes.")
    for value in values:
        if (type(value) is not list or len(value) != RINGS[ring]
                or any(type(x) is not int for x in value)):
            raise Invalid("Wrong coefficient count or noninteger coefficient.")
    if not any(any(value) for value in values):
        raise Invalid("The zero vector cannot be normalized.")
    return ring, [tuple(value) for value in values]


# Products x * conjugate(y), in the chosen integral basis.
def gaussian(x, y):
    a, b = x
    c, d = y
    return a*c + b*d, b*c - a*d


def cyclotomic5(x, y):
    coeff = [0] * 5
    for j, c in enumerate(x):
        for k, d in enumerate(y):
            coeff[(j-k) % 5] += c*d
    # omega^4 = -1 - omega - omega^2 - omega^3.
    return tuple(c - coeff[4] for c in coeff[:4])


def real_part(ring, z):
    """Convert a known real element to a + b*s, s = omega + omega^-1."""
    if ring == "gaussian":
        if z[1] != 0:
            raise ArithmeticError("Nonreal Gaussian total.")
        return z[0], 0
    if z[1] != 0 or z[2] != z[3]:
        raise ArithmeticError("Nonreal cyclotomic total.")
    return z[0] - z[2], -z[2]


def add_group(i, j):
    # The labels are two digits in F_5. There is no carry.
    return 5 * ((i//5 + j//5) % 5) + (i%5 + j%5) % 5


SHIFTS = tuple(tuple(add_group(x, a) for x in range(25)) for a in range(25))


def sum_vectors(values):
    return tuple(map(sum, zip(*values)))


def totals(ring, z):
    """Return D and T using 25 cyclic correlations of 25-component arrays."""
    product = gaussian if ring == "gaussian" else cyclotomic5
    norm = sum_vectors(product(v, v) for v in z)
    rows = []
    for shift in SHIFTS:
        f = [product(v, z[j]) for v, j in zip(z, shift)]
        for offset in SHIFTS:
            c = sum_vectors(product(f[j], v) for v, j in zip(f, offset))
            rows.append(product(c, c))
    return real_part(ring, norm), real_part(ring, sum_vectors(rows))


# Exact arithmetic in Z[s], with s^2 = 1 - s and 2s+1 = sqrt(5) > 0.
def multiply(x, y):
    a, b = x
    c, d = y
    return a*c + b*d, a*d + b*c - b*d


def sign(x):
    a, b = x
    u = 2*a - b
    if b == 0:
        return (u > 0) - (u < 0)
    if b < 0:
        return -sign((-a, -b))
    return 1 if u >= 0 or 5*b*b > u*u else -1


def quotient(x, y):
    """Unique (p,q,r) for (p+q*s)/r with positive r and common gcd one."""
    a, b = y
    p, q = multiply(x, (a-b, -b))
    r = a*a - a*b - b*b
    if not r:
        raise ArithmeticError("Zero field denominator.")
    divisor = math.gcd(math.gcd(p, q), r)
    if r < 0:
        divisor = -divisor
    return p//divisor, q//divisor, r//divisor


def decimal_text(x):
    # Keep decimal conversion below Python's minimum configurable digit limit.
    if x < 0:
        return "-" + decimal_text(-x)
    if x < 10**600:
        return str(x)
    hi, lo = divmod(x, 10**600)
    return decimal_text(hi) + f"{lo:0600d}"


def encoded(coeffs):
    return [decimal_text(c) for c in coeffs]


def report(ring, norm, total):
    if sign(norm) <= 0:
        raise ArithmeticError("Nonpositive squared norm.")
    square = multiply(norm, norm)
    denom = multiply(square, square)
    # The general Parseval lower bound is 1/13. Unitarity gives P <= 1.
    if (sign(tuple(13*t - d for t, d in zip(total, denom))) < 0
            or sign(tuple(d - t for t, d in zip(total, denom))) < 0):
        raise ArithmeticError("Purity outside its universal bounds.")
    gap = tuple(625*t - 49*d for t, d in zip(total, denom))
    direction = sign(gap)
    verdict = {-1: "STRICT_COUNTEREXAMPLE", 0: "EQUALITY", 1: "ABOVE"}[direction]
    return {"verdict": verdict, "counterexample": direction < 0, "ring": ring,
            "D": encoded(norm), "T": encoded(total), "D4": encoded(denom),
            "gap_numerator": encoded(gap),
            "purity": encoded(quotient(total, denom))}


def verify(data):
    ring, z = parse(data)
    return report(ring, *totals(ring, z))


def main(args):
    try:
        if len(args) != 1:
            raise Invalid("Expected one certificate path.")
        result = verify(read_file(args[0]))
    except Unsupported as exc:
        result = {"verdict": "OUT_OF_SCOPE", "reason": str(exc)}
    except (Invalid, OSError, UnicodeError) as exc:
        reason = str(exc) if isinstance(exc, Invalid) else "Cannot read certificate."
        result = {"verdict": "INVALID", "reason": reason}
    except ArithmeticError:
        result = {"verdict": "INTERNAL_ERROR", "reason": "Arithmetic invariant failed."}
    print(json.dumps({"problem": "PC-90564", **result}, sort_keys=True))
    return EXIT_CODES[result["verdict"]]


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
