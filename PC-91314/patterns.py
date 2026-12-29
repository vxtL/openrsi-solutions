"""Additional checks, conditional on verify.py success for these exact trials."""
import json
from pathlib import Path
from verify import R, ctx, data, need


def check():
    trials = json.loads(Path(__file__).with_name('trials.json').read_text())
    need(len(trials) == 128, 'trial count')
    previous = []
    comparisons = 0
    for n, trial in enumerate(trials, 1):
        ctx.prec = 4*248 + 12*n + 256
        k = (n+1)//2
        radius = R(0, R(10)**(-248))
        ts = [z + radius for z in data(n, trial)[:k]]
        pos = [(1/t-1).sqrt() for t in ts]
        loops = pos + ([R(0)] if n%2 == 0 else []) + [-x for x in reversed(pos)]
        need(len(loops) == n+1, 'loop count')
        if previous:
            for a,b,c in zip(loops, previous, loops[1:]):
                need(a > b > c, f'order {n} not separated')
                comparisons += 1
        previous = loops
    return comparisons


if __name__ == '__main__':
    print('127 successive pairs,', check(), 'strictly interlacing node triples')
