"""Separate four-wire lower bound via a ball of radius four (Python 3.9+)."""
from functools import lru_cache

@lru_cache(None)
def turn(p, q):
    out = []
    for a in p:
        for b in q:
            v = a ^ b
            def t(s, r):
                return bytes(sorted(x if x == r else x ^ v for x in s))
            out.append((t(p, a), t(q, b)))
    return out

front = {tuple(bytes(k << (2*j) for k in [1,2,3]) for j in range(4))}
seen = set(front)
for depth in range(5):
    overlap = sum(s[::-1] in seen for s in seen)
    print(depth, len(front), len(seen), overlap)
    if len(front) != (1,108,1917,37192,440262)[depth] or overlap:
        raise ValueError("unexpected shell or overlapping balls")
    if depth == 4:
        break
    nex = set()
    for s in front:
        for j in range(3):
            for g in turn(*s[j:j+2]):
                nex.add(s[:j] + g + s[j+2:])
        for left in turn(*s[:2]):
            for right in turn(*s[2:]):
                nex.add(left + right)
    front = nex - seen
    seen.update(front)
