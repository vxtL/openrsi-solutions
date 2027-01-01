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

from check import characteristic,strict,F
eq(characteristic([1,1]),[1,2,3,1,1])
expect(example)
expect(dict(example,lower='1/4',upper=1),False)
expect(dict(example,upper='1/80'),False)
expect(dict(example,springs=[1,'6/5',2]),False)
expect(dict(example,epsilon=0),False)
eq(strict([1,2,1],F(1)),False)
eq(strict([1,2,1],F(99,100)),True)
eq(strict([1,0,1],F(0)),False)
print("passed",count,"checks")
