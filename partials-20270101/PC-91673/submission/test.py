"""Exact regression, including both sides of the production/demo boundary."""
import json, sys
from pathlib import Path
from copy import deepcopy
from verify import validate, require, read

def cyclic(d):
    # T_j(x)=2 cos(j*theta), x=2 cos(theta). The output verifier is
    # independent of the trigonometric interpretation.
    n,M,S,f,a={
        2:(3,12,[0,1],[-3,0,1],17),
        3:(7,28,[0,1,3],[-7,0,14,0,-7,0,1],19),
        7:(48,48,[0,1,3,15,20,38,42],[1,0,-16,0,20,0,-8,0,1],19)
    }[d]
    m=len(f)-1
    P=[[2]+[0]*(m-1),[0,1]+[0]*(m-2)]
    for j in range(2,M):
        v=[0]+P[-1]
        P.append([v[l]-v[-1]*f[l]-P[-2][l] for l in range(m)])
    def z(j):
        return [P[j%M],P[(M//4-j)%M]]
    return dict(d=d,n=n,interval=[a,10,2,1],polynomial=f,scale=2,
                states=[[z((M//n)*x*j) for j in S] for x in range(n)])

def reject(fn,*args,**kw):
    try:fn(*args,**kw)
    except ValueError as error:return str(error)
    raise ValueError("bad certificate accepted")

def run(save=False):
    for d in (2,3,7):
        doc=cyclic(d)
        out=validate(doc,demo=True)
        require(out['scope']=='control only',"scope")
        print(json.dumps(out,sort_keys=True))
        reject(validate,doc)
        if save: Path("demo%d.json"%d).write_text(json.dumps(doc,separators=(',',':'))+'\n')
        # A rational non-torsion phase on one column preserves every moment.
        t=deepcopy(doc)
        t['scale']*=5
        for row in t['states']:
            for j,(x,y) in enumerate(row):
                a,b=(3,4) if j==1 else (5,0)
                row[j]=[[a*r-b*s for r,s in zip(x,y)],[a*s+b*r for r,s in zip(x,y)]]
        require(validate(t,demo=True)==out,"coordinate gauge")
        bad=deepcopy(t)
        bad['states'][1][1]=bad['states'][0][1]
        reject(validate,bad,demo=True)
        bad=deepcopy(t)
        bad['states'][0][0][0][0]+=1
        reject(validate,bad,demo=True)
        for change in (dict(interval=[3,1,4,1]),dict(interval=[2,0,4,1]),dict(scale=True),
                       dict(polynomial=[1,0,2]),dict(states=doc['states'][:-1]),dict(accepted=True)):
            reject(validate,dict(doc,**change),demo=True)
    candidate=dict(doc,n=43,states=doc['states'][:43])
    reason=reject(validate,candidate)
    require("overlap failed" in reason,"production near miss")
    print("d=7,n=43 truncation rejected:",reason)
    reject(read,b'{"n":43,"n":43}')
    print("gauge, mutation, schema and scope tests passed")
if __name__=='__main__':run(sys.argv[1:]==['--write'])
