"""Bounded JSON certificate I/O. No dependencies, no imports from the submission."""

import json, os, stat, sys


def read(path):
    def invalid(*_):
        raise ValueError("noninteger number or more than 100 digits")

    def integer(s):
        return int(s) if len(s.lstrip("-")) <= 100 else invalid()

    def unique(pairs):
        if len(pairs) != len(dict(pairs)):
            raise ValueError("duplicate key")
        return dict(pairs)

    file = os.open(path, os.O_RDONLY | getattr(os, "O_NOFOLLOW", 0) | getattr(os, "O_NONBLOCK", 0))
    with os.fdopen(file, "rb") as stream:
        if not stat.S_ISREG(os.fstat(file).st_mode):
            raise ValueError("regular file required")
        data = stream.read(1048577)
    if len(data) > 1048576:
        raise ValueError("file exceeds one MiB")
    return json.loads(
        data.decode("utf8"),
        parse_constant=invalid,
        parse_float=invalid,
        parse_int=integer,
        object_pairs_hook=unique,
    )


def require(ok, why="invalid input"):
    if not ok:
        raise ValueError(why)


def main(run):
    try:
        require(len(sys.argv) == 2, "expected a single JSON file")
        result = run(read(sys.argv[1]))
    except (ValueError, RecursionError, OSError) as ex:
        print(json.dumps(dict(verdict="INVALID", message=str(ex))))
        raise SystemExit(2)
    print(json.dumps(result, sort_keys=True))
    raise SystemExit(0 if result["accepted"] else 1)


from math import gcd, lcm
from fractions import Fraction as F


def primitive(a):
    while a and not a[-1]:
        a.pop()
    if not a:
        return []
    scale = lcm(*(c.denominator for c in a))
    values = [int(c * scale) for c in a]
    g = gcd(*values)
    return [x // g for x in values]


def remainder(a, b):
    r = list(a)
    while len(r) >= len(b):
        q = F(r[-1], b[-1])
        for i, c in enumerate(reversed(b)):
            r[-1 - i] -= q * c
        while r and not r[-1]:
            r.pop()
    return primitive(r)


def common(a, b):
    while b:
        a, b = b, remainder(a, b)
    return primitive(a)


def sturm(a):
    s = [a]
    if len(a) > 1:
        s.append(primitive([i * a[i] for i in range(1, len(a))]))
    while len(s) > 1:
        r = remainder(s[-2], s[-1])
        if not r:
            break
        s.append([-x for x in r])
    return s


def value(p, x):
    t = 0
    for c in reversed(p):
        t = t * x + c
    return t


def variations(s, x):
    v = [value(p, x) for p in s]
    nz = [t for t in v if t]
    return sum(i * j < 0 for i, j in zip(nz, nz[1:]))


def count(s, x, y):
    return variations(s, x) - variations(s, y)


def compare(a, b):
    polys = [a, b, common(a, b)]
    chains = list(map(sturm, polys))
    lo, hi = F(-1), F(1)
    require(all(value(p, lo) and value(p, hi) for p in polys))
    ca, cb, cg = [count(s, lo, hi) for s in chains]
    require(min(ca, cb) > 0, "no interior root")
    for _ in range(512):
        if ca == cb == cg == 1:
            return 0
        # Test distinct internal points to avoid using roots as endpoints.
        mid = (lo + hi) / 2
        for t in range(len(a) + len(b)):
            if value(a, mid) and value(b, mid):
                break
            mid = (mid + hi) / 2
        else:
            raise ValueError("split failed")
        na, nb, ng = [count(s, mid, hi) for s in chains]
        if bool(na) != bool(nb):
            return 1 if na else -1
        if na:
            lo = mid
            ca, cb, cg = na, nb, ng
        else:
            hi = mid
    raise ValueError("root separation limit")


def component(edges, start=0):
    reached = {start}
    while True:
        old = len(reached)
        for u, v, _, _ in edges:
            if u in reached or v in reached:
                reached.update([u, v])
        if len(reached) == old:
            return old


def polynomial(n, edges):
    # Fix one spin. Its global flip contributes the same cosine.
    weights = [0] * (n + 1)
    terms = [((1 << u) | (1 << v), a, b) for u, v, a, b in edges]
    for bits in range(1 << (n - 1)):
        product = 1
        for mask, a, b in terms:
            product *= b if bits & mask in (0, mask) else a
        weights[abs(n - 2 * bin(bits).count("1"))] += product
    pol = [weights[0]] + [0] * n
    prev, cur = [1], [0, 1]
    for k in range(1, n + 1):
        for i, c in enumerate(cur):
            pol[i] += weights[k] * c
        nxt = [0] + [2 * c for c in cur]
        for i, c in enumerate(prev):
            nxt[i] -= c
        prev, cur = cur, nxt
    return primitive(pol)


def check(obj):
    require(type(obj) == dict and set(obj) == {"n", "d", "edges"})
    n, d, edges = obj["n"], obj["d"], obj["edges"]
    require(type(n) == type(d) == int and n >= 2 and d >= 2 and n * d <= 20)
    require(type(edges) == list and 1 <= len(edges) and d * len(edges) <= 56)
    base, lift = [], []
    for e in edges:
        require(type(e) == list and len(e) == 5)
        u, v, a, b, perm = e
        require(all(type(q) == int for q in e[:4]) and 0 <= u < n and 0 <= v < n and u != v)
        require(
            0 < a < b <= 1000000
            and type(perm) == list
            and len(perm) == d
            and all(type(x) == int for x in perm)
            and sorted(perm) == list(range(d))
        )
        base.append((u, v, a, b))
        lift.extend((u * d + i, v * d + j, a, b) for i, j in enumerate(perm))
    require(component(base) == n, "disconnected base")
    # Every lifted component covers the base. Check all, including those missing vertex zero.
    trivial = all(component(lift, i) == n for i in range(d))
    p, q = polynomial(n, base), polynomial(n * d, lift)
    sign = compare(p, q)
    require(not trivial or sign == 0, "trivial-cover mismatch")
    return dict(
        accepted=not trivial and sign >= 0,
        trivial=trivial,
        first_zero_cover_vs_base=["EARLIER", "EQUAL", "LATER"][sign + 1],
        base=p,
        cover=q,
    )


if __name__ == "__main__":
    main(check)
