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


# Exact pairs in Z[i]. Overall scaling of each input ray is immaterial.
Z = (0, 0)


def vector(row, n):
    require(type(row) == list and len(row) == n, "wrong vector dimension")
    require(all(type(a) == list and len(a) == 2 and all(type(x) == int for x in a) for a in row))
    v = list(map(tuple, row))
    require(any(z != Z for z in v), "zero vector")
    return v


def inner(a, b):
    x = y = 0
    for (r, s), (u, v) in zip(a, b):
        x += r * u + s * v
        y += r * v - s * u
    return x, y


def pauli(v, a, b):
    w = []
    for j in range(len(v)):
        x, y = v[j ^ a]
        w.append((-x, -y) if bin((j ^ a) & b).count("1") % 2 else (x, y))
    return w


from itertools import combinations


def check(rows):
    require(type(rows) == list and 5 <= len(rows) <= 32)
    v = [vector(r, 5) for r in rows]
    n = len(v)
    norms = [inner(x, x)[0] for x in v]
    neighbors = [0] * n
    for i, j in combinations(range(n), 2):
        a, b = inner(v[i], v[j])
        require(a * a + b * b < norms[i] * norms[j], "projectively repeated ray")
        if a == b == 0:
            neighbors[i] |= 1 << j
            neighbors[j] |= 1 << i

    def cliques(chosen, avail, need):
        if need == 0:
            yield chosen
            return
        while avail:
            bit = avail & -avail
            avail ^= bit
            yield from cliques(chosen | bit, avail & neighbors[bit.bit_length() - 1], need - 1)

    bases = list(cliques(0, (1 << n) - 1, 5))
    nodes = 0

    def search(selected, free):
        nonlocal nodes
        nodes += 1
        if nodes > 250000:
            raise ValueError("inconclusive: search limit")
        masks = [b & free for b in bases if not b & selected]
        if not masks:
            return selected
        m = min(masks, key=lambda x: bin(x).count("1"))
        while m:
            bit = m & -m
            m ^= bit
            sol = search(selected | bit, free & ~(bit | neighbors[bit.bit_length() - 1]))
            if sol is not None:
                return sol
        return None

    ans = search(0, (1 << n) - 1)
    return dict(
        accepted=ans is None,
        verdict="UNCOLOURABLE" if ans is None else "COLOURABLE",
        rays=n,
        bases=len(bases),
        orthogonal_pairs=sum(bin(t).count("1") for t in neighbors) // 2,
        search_nodes=nodes,
        colour_one=None if ans is None else [j for j in range(n) if ans >> j & 1],
    )


if __name__ == "__main__":
    main(check)
