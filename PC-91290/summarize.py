"""Check the span coverage in the local replay log and total its leaves.

This checks bookkeeping only. To recompute the bounds, run parallel.py.
"""
from ast import literal_eval
from collections import Counter, defaultdict
from pathlib import Path
from check import G, S


def summarize(lines):
    spans = defaultdict(list)
    totals = defaultdict(Counter)
    for line in lines:
        raw_p, body = line.split(" ", 1)
        raw_span, rest = body.split(") ", 1)
        raw_counts, elapsed = rest.rsplit(" ", 1)
        lo, hi = literal_eval(raw_span + ")")
        p = int(raw_p)
        counts = literal_eval(raw_counts)
        if not (G <= lo < hi <= S):
            raise ValueError("out of range")
        if not counts or set(counts) - {"power", "length", "chord", "compression"}:
            raise ValueError("unknown exclusion")
        if any(type(v) is not int or v <= 0 for v in counts.values()):
            raise ValueError("bad count")
        spans[p].append((lo, hi))
        totals[p].update(counts)
    if sorted(spans) != [500000000, 505000000]:
        raise ValueError("missing power range")
    for p, parts in spans.items():
        position = G
        for lo, hi in sorted(parts):
            if position != lo:
                raise ValueError(("gap or overlap", p, position, lo))
            position = hi
        if position != S:
            raise ValueError(("uncovered tail", p, position))
    return totals


if __name__ == "__main__":
    groups = summarize(Path(__file__).with_name("run.txt").read_text().splitlines())
    for p, counts in sorted(groups.items()):
        print(p, dict(counts))
    print("covered", sum(sum(g.values()) for g in groups.values()), "terminal boxes")
