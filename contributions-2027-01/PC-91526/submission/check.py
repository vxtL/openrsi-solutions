"""Exact F4 comparison with the PC-91526 spike, Python 3.9+."""

from fractions import Fraction
from math import comb


def read_certificate(path, name, size):
    import json, os, stat

    def reject(*_):
        raise ValueError("use integers of at most 128 digits")

    def unique(pairs):
        if len(dict(pairs)) != len(pairs):
            raise ValueError("duplicate key")
        return dict(pairs)

    def integer(s):
        return int(s) if len(s.lstrip("-")) <= 128 else reject()

    fd = os.open(path, os.O_RDONLY | getattr(os, "O_NONBLOCK", 0) | getattr(os, "O_NOFOLLOW", 0))
    with os.fdopen(fd, "rb") as f:
        if not stat.S_ISREG(os.fstat(fd).st_mode):
            raise ValueError("not a regular file")
        data = f.read(65537)
    if len(data) > 65536:
        raise ValueError("input too long")
    obj = json.loads(
        data.decode("utf-8"),
        parse_float=reject,
        parse_int=integer,
        parse_constant=reject,
        object_pairs_hook=unique,
    )
    if type(obj) != dict or set(obj) != {name} or type(obj[name]) != list:
        raise ValueError("expected a single " + name + " array")
    rows = obj[name]
    if not all(
        type(v) == list and len(v) == size and all(type(n) == int for n in v) for v in rows
    ):
        raise ValueError("invalid row or noninteger field")
    return rows


def sign_at_spike(coeffs):
    # Reduce modulo 8c^3+4c^2+2c+3. Norm sign equals the sign at its real root.
    def reduce_poly(a):
        a = list(map(Fraction, a))
        while len(a) > 3:
            high = a.pop() / 8
            for k, n in enumerate((3, 2, 4)):
                a[k - 3] -= high * n
        return a

    a, b, c = reduce_poly(coeffs)
    d, e, f = reduce_poly([0, a, b, c])
    g, h, i = reduce_poly([0, d, e, f])
    norm = a * (e * i - f * h) - d * (b * i - c * h) + g * (b * f - c * e)
    return (norm > 0) - (norm < 0)


def compare(score):
    den = [comb(4, j) * 4 ** (4 - j) for j in range(5)]
    extra = [30 * comb(4, j) * 2 ** (4 - j) + s for j, s in enumerate([120, 0, -240, 0, 225])]
    return sign_at_spike([(score - 1) * d - z for d, z in zip(den, extra)])


def score_of(v):
    if len(v) != 16:
        raise ValueError("expected sixteen amplitudes")
    norm = sum(x * x + y * y for x, y in v)
    if not norm:
        raise ValueError("zero state")
    total = 0
    for a in range(16):
        for b in range(16):
            re = im = 0
            for j, (x, y) in enumerate(v):
                u, w = v[j ^ a]
                sign = (-1) ** bin(b & j).count("1")
                re += sign * (u * x + w * y)
                im += sign * (u * y - w * x)
            total += (re * re + im * im) ** 2
    return Fraction(total, norm**4)


def check(path):
    score = score_of(read_certificate(path, "amplitudes", 2))
    sign = compare(score)
    return dict(
        accepted=sign < 0,
        verdict={-1: "STRICT_COUNTEREXAMPLE", 0: "EQUAL", 1: "ABOVE"}[sign],
        F4=str(score),
    )


if __name__ == "__main__":
    import sys, json

    try:
        if len(sys.argv) != 2:
            raise ValueError("provide one certificate path")
        answer = check(sys.argv[1])
    except (OSError, ValueError, RecursionError) as exc:
        print(json.dumps(dict(verdict="INVALID", message=str(exc))))
        raise SystemExit(2)
    print(json.dumps(answer, sort_keys=True))
    raise SystemExit(0 if answer["accepted"] else 1)
