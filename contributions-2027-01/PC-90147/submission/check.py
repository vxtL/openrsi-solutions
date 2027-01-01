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


def evaluate(rows, k):
    require(type(rows) == list and len(rows) == k)
    cols = [vector(r, 128) for r in rows]
    norms = [inner(c, c)[0] for c in cols]
    for i in range(k):
        for j in range(i):
            require(inner(cols[i], cols[j]) == Z, "not orthogonal")
    count = 0
    for a in range(128):
        for b in range(128):
            if not 1 <= bin(a | b).count("1") <= 2:
                continue
            count += 1
            w = [pauli(u, a, b) for u in cols]
            target = inner(cols[0], w[0])
            for i, u in enumerate(cols):
                for j, t in enumerate(w):
                    z = inner(u, t)
                    if (i != j and z != Z) or (
                        i == j and any(x * norms[0] != y * norms[i] for x, y in zip(z, target))
                    ):
                        return dict(
                            accepted=False,
                            verdict="FAILS_COMPRESSION",
                            x_mask=a,
                            z_mask=b,
                            i=i,
                            j=j,
                        )
    require(count == 210, "unexpected Pauli count")
    return dict(accepted=True, verdict="SCALAR_COMPRESSIONS", operators=count, dimension=k)


def check(rows):
    return evaluate(rows, 3)


if __name__ == "__main__":
    main(check)
