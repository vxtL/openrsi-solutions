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

from check import enclosure
eq(expect(example)['result'],'strictly favors balanced')
expect(dict(example,sites=[0,2]),False)
expect(dict(example,sites=[0,0]),False)
expect(dict(example,trial=[0,1]),False)
expect(dict(example,trial=[1,1]),False)
expect(dict(example,period=True),False)
from fractions import Fraction as F
for N in [20,3000]:
    z=enclosure(2,N)
    # The even and odd sums excluding n=0 are sqrt(2)-1 and 2-sqrt(2).
    eq((z[0][0]+1)**2<2<(z[0][1]+1)**2,True)
    eq((2-z[1][1])**2<2<(2-z[1][0])**2,True)
nondivisible=dict(period=15,sites=list(range(7)),
    trial=[1000,857,727,607,495,385,269],
    balanced=[1000,984,966,945,919,882,813],steps=3000)
eq(expect(nondivisible)['result'],'strictly favors balanced')
print("passed",count,"checks")
