import json
from pathlib import Path
from copy import deepcopy
from check import check,unique
example=json.loads(Path(__file__).with_name('example.json').read_text(),object_pairs_hook=unique)
count=0
def expect(a,ok=True):
    global count
    try:
        result=check(deepcopy(a))
    except (ValueError,ArithmeticError):
        if ok:raise
        count+=1
        return None
    if not ok:raise AssertionError("accepted invalid certificate")
    count+=1
    return result
def eq(a,b):
    global count
    if a!=b:raise AssertionError((a,b))
    count+=1
expect(dict(example,extra=1),False)
expect({},False)
expect(None,False)
try: json.loads('{"x":1,"x":2}',object_pairs_hook=unique)
except ValueError:count+=1
else:raise AssertionError('duplicate key')

eq(expect(example)['eigenvalue_squared'],64)
expect(dict(example,witness={'XIIY':1}),False)
expect(dict(example,witness={}),False)
expect(dict(example,observed=['IIII','YIII']),False)
expect(dict(example,observed=['IIII','IIII']),False)
expect(dict(example,observed=[]),False)
expect(dict(example,witness={'YYYY':True}),False)
u=deepcopy(example)
u['witness']['YIII']=-1
expect(u,False)
# Omit precisely the eight Pauli strings supporting the witness.
from itertools import product
u=deepcopy(example)
u['observed']=[''.join(w) for w in product('IXYZ',repeat=4) if ''.join(w) not in u['witness']]
eq(expect(u)['measured'],248)
# A noncommuting witness, 8 times the off-diagonal coupling between
# |0000> and |1111> + 2|0011>. Its two nonzero eigenvalues square to 320.
coefs={}
for letters in product('IXYZ',repeat=4):
    word=''.join(letters)
    flip=sum(1<<i for i,c in enumerate(reversed(word)) if c in 'XY')
    if flip in (15,3) and word.count('Y')%2==0:
        coefs[word]=(1 if flip==15 else 2)*(-1)**(word.count('Y')//2)
observed=[''.join(w) for w in product('IXYZ',repeat=4) if ''.join(w) not in coefs]
trial=dict(observed=observed,witness=coefs)
eq(expect(trial)['eigenvalue_squared'],320)
eq(expect(trial)['measured'],240)
trial['witness']['XXXX']+=1
expect(trial,False)
print("passed",count,"checks")
