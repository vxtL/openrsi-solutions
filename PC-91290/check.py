"""Integer certificate search for PC-91290. Python 3.9+."""
from math import isqrt
from collections import Counter
from time import monotonic
S = 10 ** 9
G = 344000000

def ceil(x, y=S):
    return -(-x // y)

def root(x):
    return isqrt(x * S)

def E(P):
    if 3 * P <= S:
        return ceil(5 * S - 9 * P, 54)
    if P >= S:
        return 0
    h = root((3 * P - S) // 2)
    return ceil((S + 2 * h) * (S - h) ** 2, 27 * S ** 2)

def possible(box, p):
    # Each name in lower/upper case is a pair of outward bounds.
    # p is p0, the lower endpoint used to form the monotone relaxation.
    c, C, r, R, k, K = box
    Q = p * p // S
    d, D = (c - G, C - G)
    dc, DC = (d * d // S, ceil(D * D))
    cc, CC = (c * c // S, ceil(C * C))
    rr, RR = (r * r // S, ceil(R * R))
    j = root(r * rr // S) * cc // S
    Y = j * j // S
    if 4 * Y * S * S > D * (S + D) ** 2:
        return 'power'
    z = R * (S - R) // (R - Q)
    u = root(S - k * k // S) + 1
    z = z * (S + k * root(max(0, S - ceil(Q * S, rr))) // S) // u
    M = z * z // S
    if Q * M > RR * (S - cc):
        return 'length'
    L = (S - Q) * M // S
    B = (S + Q) * M // S
    penalty = min(root(r * rr // S) - ceil(r * r), root(R * (R * R // S) // S) - RR) * cc // S

    # X bounds (1-p_actual**2) Z**2 from below. Both returned
    # quantities bound the values of the convex tests from above.
    def pair(w, W, X):
        t = (S - rr + ceil((RR - Q) * W) - X + 3) // 4
        P = rr * cc // S + (S - RR + (rr + Q) * w // S + B) // 4
        U = max(DC - j, t - penalty)
        F = ceil(2 * U * (DC if U >= 0 else dc) + ceil(8 * D * K * E(P)) - max(0, j - DC) ** 2)

        def cubic(T, y):
            V = max(DC, ceil(RR * T) + t)
            x = (D + root(6 * V - 2 * dc) + 3) // 3
            return ceil(D * (2 * x - D) * x * x, S ** 3) - y
        H = max(cubic(CC, Y), cubic((S + CC + 1) // 2, r * rr * cc // S ** 2))
        return (F, H)

    # Test for incompatibility on the segment [(f,h), (g,i)].
    def interp(f, h, g, i):
        if max(f, g) < 0 or max(h, i) < 0:
            return True
        return f < 0 and i < 0 and (f * i > h * g) or (h < 0 and g < 0 and (h * g > f * i))

    def ruled(w, W, X):
        f, h = pair(0, 0, X)
        g, i = pair(w, W, X)
        if interp(f, h, g, i):
            return True
        if min(f, h) >= 0 or min(g, i) >= 0:
            return False
        a, b = pair(w // 2, (W + 1) // 2, X)
        return interp(f, h, a, b) and interp(a, b, g, i)
    if ruled(S - CC, S - cc, L):
        return 'chord'
    if p > S // 2:
        return None
    # Only the subdomain 1/2 <= p_actual <= 101/200 remains.
    # lam and lm enclose lambda.  A is a lower norm, b an upper norm.
    P = 505000000
    ulo = root(S - ceil(K * K))
    q = r * S // P
    if ulo == 0 or q * ulo <= S * S:
        return None
    lam = (k + ulo * root(q * q // S - S) // S) * S // (S + ceil(2 * R * u))
    lm = ceil(K + ceil(u * (root(ceil(4 * R * R) - S) + 1)), 1)
    lm = ceil(lm * S, S + q * ulo // S)
    a1 = max(0, r - ceil((S - lam * k // S) * P, ulo))
    a2 = max(0, lam * r // S + (lam - K) * S // (2 * u)) if lam >= K else 0
    A = root((a1 * a1 + a2 * a2) // S)
    if A <= 0:
        return None
    b1 = max(abs(lam * (S // 2) + (lam - K) * S * S // (ulo if lam < K else u)), abs(lm * P + ceil((lm - k) * S * S, ulo if lm >= k else u)))
    b2 = ceil((S - lam * k // S) * S, ulo) - S // 2
    b = root(ceil(ceil(b1) * ceil(b1) + b2 * b2)) + 1
    Z = ceil(r * (S - r), r - Q)
    Z = ceil(Z * (S + ceil(K * (root(S - Q * S // RR) + 1))), ulo)
    if c < 610000000 or K > 285000000 or R < 570000000 or (r > 700000000):
        return None
    # Every jump tests both sides of Z = z0 + epsilon.
    for jump in [3500000, 4500000]:
        X = (S - P * P // S) * (z + jump) ** 2 // S ** 2
        if not ruled(S - CC, S - cc, X):
            continue
        zz = Z + jump
        pos = 2 * (zz - (S - R) * (S + k) // u)
        neg = ceil(2 * max(0, (S - ulo // 2) * zz - (S - R) * ulo) * S, q * ulo - S * S)
        a = max(pos, neg, 0)
        sq = ceil(4 * R * (S - lam * lam // S) * (2 * R - S // 2) * jump, S ** 3)
        y = ceil((root(sq) + 1) * S + b * (root(ceil(zz * zz) - M) + 1), A)
        limit = ceil(a * a + y * y)
        if limit < S - cc and ruled(min(limit, S - CC), limit, L):
            return 'compression'
    return None

def check(p, span=(G, S)):
    todo = [(*span, p, S, 0, S)]
    counts = Counter()
    start = monotonic()
    while todo:
        b = todo.pop()
        why = possible(b, p)
        if why:
            counts[why] += 1
            continue
        c, C, r, R, k, K = b
        i = max(range(3), key=lambda i: (b[2 * i + 1] - b[2 * i]) * [3, 5, 1][i]) * 2
        m = (b[i] + b[i + 1]) // 2
        if m <= b[i]:
            raise ValueError((p, b, counts))
        todo.extend([b[:i] + (m,) + b[i + 1:], b[:i + 1] + (m,) + b[i + 2:]])
    print(p, span, dict(counts), monotonic() - start, flush=True)
if __name__ == '__main__':
    check(505000000)
    check(500000000)
