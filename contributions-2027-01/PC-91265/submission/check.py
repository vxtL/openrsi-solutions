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


def shift(v, power, L):
    p = power % (2 * L)
    return (
        list(v)
        if p == 0
        else [(-1 if ((i - p) // L) % 2 else 1) * v[(i - p) % L] for i in range(L)]
    )


def mix(a, b, u, v, L):
    w = shift(u, L // 2, L)
    z = shift(v, L // 2, L)
    return [a[0] * x + a[1] * y + b[0] * s + b[1] * t for x, y, s, t in zip(u, w, v, z)]


def target(i):
    return i ^ ((i >> 2) & 1)


def check(obj):
    require(type(obj) == dict and set(obj) == {"L", "pulses"})
    L, ops = obj["L"], obj["pulses"]
    require(type(L) == int and L in (8, 16, 32, 64, 128))
    require(type(ops) == list and len(ops) <= 180)
    rows = [[[int(i == j)] + [0] * (L - 1) for j in range(8)] for i in range(8)]
    steps = 0
    for op in ops:
        require(type(op) == list and len(op) in (2, 3) and type(op[1]) == int)
        if op[0] == "drift":
            require(len(op) == 2 and 0 < op[1] <= 4 * L)
            steps += op[1]
            for i, row in enumerate(rows):
                a, b, c = [1 - 2 * ((i >> bit) & 1) for bit in (2, 1, 0)]
                phase = -op[1] * b * (a + c) // 2
                rows[i] = [shift(v, phase, L) for v in row]
        else:
            require(len(op) == 3 and 1 <= op[1] <= 3)
            bit = 1 << (3 - op[1])
            if op[0] == "phase":
                require(type(op[2]) == int)
                for i in range(8):
                    if i & bit:
                        rows[i] = [shift(v, op[2], L) for v in rows[i]]
            else:
                require(op[0] == "local" and type(op[2]) == list and len(op[2]) == 2)
                x, y = [vector(v, 2) for v in op[2]]
                require(inner(x, y) == Z and inner(x, x) == inner(y, y), "nonunitary local gate")
                for i in range(8):
                    if i & bit:
                        continue
                    u, v = rows[i], rows[i | bit]
                    rows[i], rows[i | bit] = [
                        [mix(*r, s, t, L) for s, t in zip(u, v)] for r in (x, y)
                    ]
    pivot = rows[0][0]
    zero = [0] * L
    gate = any(pivot) and all(
        z == (pivot if i == target(j) else zero)
        for i, row in enumerate(rows)
        for j, z in enumerate(row)
    )
    faster = 2 * steps**2 < 3 * L**2
    return dict(accepted=gate and faster, exact_gate=gate, faster=faster, JT=[steps, L])


if __name__ == "__main__":
    main(check)
