#!/usr/bin/env python3
"""Second standard-library replay of PC-91017 witnesses, Python 3.9+.

    python3 -B -S independent.py 7 ring14.jsonl.gz

Only the proof and the file layout are needed. The state graph is indexed by
descending binary words. Panel checks use ordinary powers of x >= 0 after
r = (p + (p+1)*x)/(4*(1+x)), p=0,1,2,3. No floating-point arithmetic.
"""
import argparse
import gzip
import json
from fractions import Fraction
from math import comb

K = 10**26
H = 10**12


def graph(n):
    # The most significant bit represents site 0. Among words of fixed
    # weight, descending numeric order lists occupied tuples lexicographically.
    length = 2*n
    masks = [w for w in range(2**length-1, -1, -1) if bin(w).count('1') == n]
    size = comb(length, n)
    if len(masks) != size:
        raise ValueError("wrong number of states")
    index = {w: i for i, w in enumerate(masks)}
    out = [0]*size
    inc = [0]*size
    bonds = []
    for site in range(length):
        first = 1 << (length-1-site)
        pair = first | (1 << (length-1-(site+1) % length))
        edges = []
        for i, w in enumerate(masks):
            if w & pair == first:
                j = index[w ^ pair]
                edges.append((i, j))
                out[i] += 1
                inc[j] += 1
        if len(edges) != comb(length-2, n-1):
            raise ValueError("wrong number of jumps")
        bonds.append(edges)
    if inc != out:
        raise ValueError("unbalanced unit-rate graph")
    return masks, out, bonds


def rows(stream, size):
    limit = 80*size+3
    while True:
        line = stream.readline(limit+1)
        if not line or len(line) > limit or not line.endswith(b'\n'):
            raise ValueError("missing, truncated or oversized row")
        values = json.loads(line.decode("ascii"))
        if (type(values) is not list or len(values) != size
                or any(type(v) is not int for v in values)):
            raise ValueError("expected one integer per state")
        yield values


def apply(groups, h):
    y = [0]*len(h)
    for pairs in groups:
        for src, dst in pairs:
            y[src] += h[dst] - h[src]
    return y


def residual(n, rhs, lhs):
    raw = [a-b for a, b in zip(rhs, lhs)]
    size = len(raw)
    total = sum(raw)
    return Fraction(n*n*sum(abs(size*w-total) for w in raw), size)


def observables(n, masks, out, bonds, source):
    size = len(masks)
    u = next(source)
    eu = residual(n, (K*a for a in out), apply(bonds, u))
    low, high = {}, {}
    for d in range(1, n+1):
        slow = [bonds[0], bonds[d]]
        v = next(source)
        ev = residual(n, apply(slow, u), apply(bonds, v)) + 4*n*n*size*eu
        high[d] = (apply(slow, v), K, 2*ev/K)

        # A jump at 0 contributes 2(d-k)/(d+1), a jump at d gives 2k/(d+1).
        segment = ((1 << d)-1) << (2*n-1-d)
        f = [0]*size
        for i, _ in bonds[0]:
            f[i] += 2*(d-bin(masks[i] & segment).count('1'))
        for i, _ in bonds[d]:
            f[i] += 2*bin(masks[i] & segment).count('1')
        low[d] = (f, d+1, Fraction(0))
    return low, high


def extrema(p, d, bonds, obs, source):
    # Multiply corrected observable by (1+x)^9. The control polynomial
    # contributes (A+xB) * sum_j binom(8,j) h_j x^j / (4H), where
    # A=4F+pR, B=4F+(p+1)R. Normalize the ith coefficient by binom(9,i).
    f, denom, err = obs
    fast = [edges for j, edges in enumerate(bonds) if j not in (0, d)]
    slow = [bonds[0], bonds[d]]
    carry = [0]*len(f)
    bounds = []
    for i in range(10):
        width = 4*H*comb(9, i)
        if i < 9:
            h = next(source)
            factor = denom*comb(8, i)
            a = apply(fast, h)
            b = apply(slow, h)
            for k, (fast_k, slow_k) in enumerate(zip(a, b)):
                value = factor*(4*fast_k+p*slow_k)
                carry[k] += value
                a[k] = value + factor*slow_k
        for k, value in enumerate(f):
            carry[k] += width*value
        bounds.append((Fraction(min(carry), width*denom)-err,
                       Fraction(max(carry), width*denom)+err))
        if i < 9:
            carry = a
    return bounds


def check(n, stream):
    if type(n) is not int or not 2 <= n <= 10:
        raise ValueError("expected an integer particle count from 2 through 10")
    masks, out, bonds = graph(n)
    source = rows(stream, len(masks))
    low, high = observables(n, masks, out, bonds, source)
    floors = []
    for p in range(4):
        obs = low if p < 2 else high
        cover = {d: extrema(p, d, bonds, obs[d], source)
                 for d in range(1, n+1)}
        # Extend by reflection before comparing all allowed spacings.
        for d in range(n+1, 2*n):
            cover[d] = cover[2*n-d]
        panel = []
        for d in range(2, 2*n-1):
            g = min(2*center[0]-left[1]-right[1]
                    for left, center, right in zip(cover[d-1], cover[d], cover[d+1]))
            threshold = Fraction(1 if p < 2 else 7, 1000)
            if g <= threshold:
                raise ValueError(f"insufficient margin at p={p}, d={d}: {g}")
            if d <= n:
                panel.append((10**8*g)//1)
        floors.append(panel)
    if stream.read(1):
        raise ValueError("unexpected data after final control vector")
    return floors


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("n", type=int, choices=range(2, 11))
    ap.add_argument("witness", help="gzip-compressed JSON Lines")
    args = ap.parse_args()
    with gzip.open(args.witness, "rb") as stream:
        result = check(args.n, stream)
    print(json.dumps({"n": args.n, "margin_floors": result}))
    print(f"PASS n={args.n}, {2*args.n} sites")
