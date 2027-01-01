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

from check import exp_minus,F,estimate
eq(expect(example)['strict_maxima_at_least'],2)
expect(dict(example,points=[1,3,3]),False)
expect(dict(example,lines=[[1,1],[1,2]]),False)
expect(dict(example,lines=[[1,-1]]),False)
expect(dict(example,lines=[[1,1]]),False)
expect(dict(example,terms=1),False)
from decimal import Decimal,localcontext
with localcontext() as c:
    c.prec=75
    from check import D
    for i in [1,2,10,70,1000]:
        lo,hi=exp_minus(F(i,7))
        v=(-Decimal(i)/7).exp()*D
        eq(lo<=v<=hi,True)
print("passed",count,"checks")
