"""Replay global checks and emit the results. Any mismatch raises."""
import json
from pathlib import Path

from verify import load, verify


def replay():
    paths = ['family%d.json' % i for i in range(2,10)]+['sparse.json']
    for name in paths:
        data = load(Path(__file__).with_name(name))
        ans = verify(data,complete=True)
        expected = 4 if name=='sparse.json' else 5*int(name[6])-5
        if ans['counterexample'] or ans['exact_count']!=expected:
            raise RuntimeError('unexpected result for '+name)
        print(json.dumps(dict(file=name, error=data['error'], **ans),sort_keys=True))


if __name__=='__main__':
    replay()
