"""Local exact certificate validator. See README.md for semantics and limits."""
import sys,json,re,math,itertools
from fractions import Fraction as F

def need(condition,why='invalid certificate'):
    if not condition:
        raise ValueError(why)

def integer(v,lo=0,hi=10**60):
    need(type(v) is int and lo<=v<=hi,'integer out of range')
    return v

def q(v):
    if type(v) is int:
        return F(integer(v,-10**60))
    need(type(v) is str and len(v)<=125 and re.fullmatch(r'-?[0-9]{1,60}(/[1-9][0-9]{0,59})?',v),'expected integer or rational')
    return F(v)

def arr(v,n):
    need(type(v) is list and len(v)==n,'wrong length')
    return v

def fields(a,names):
    need(type(a) is dict and set(a)==set(names.split()),'unexpected or missing field')

def unique(pairs):
    d=dict(pairs)
    need(len(d)==len(pairs),'duplicate key')
    return d


def characteristic(k):
    p=[1]
    prev=[]
    for i,c in enumerate(k):
        b=k[i-1] if i else 0
        z=[F(0)]*(len(p)+2)
        for j,u in enumerate(p):
            z[j]+=(b+c)*u
            if not i:z[j+1]+=u
            z[j+2]+=u
        for j,u in enumerate(prev):z[j]-=b*b*u
        prev,p=p,z
    return p

def strict(p,b):
    d=len(p)-1
    a=[sum(p[k]*math.comb(k,j)*(-b)**(k-j) for k in range(j,d+1))
       for j in range(d,-1,-1)]
    H=[[a[2*j+1-i] if 0<=2*j+1-i<=d else F(0) for j in range(d)] for i in range(d)]
    # Leading determinants are products of the pivots in this elimination.
    for i in range(d):
        if H[i][i]<=0:return False
        for j in range(i+1,d):
            if H[j][i]:
                c=H[j][i]/H[i][i]
                for k in range(i+1,d):H[j][k]-=c*H[i][k]
    return True

def check(a):
    fields(a,'springs epsilon lower upper')
    need(type(a['springs']) is list and 2<=len(a['springs'])<=32)
    eps=q(a['epsilon'])
    k=list(map(q,a['springs']))
    need(eps>0 and all(1<=v<=1+eps for v in k))
    lo,hi=q(a['lower']),q(a['upper'])
    need(0<=lo<hi)
    p=characteristic(k)
    need(strict(p,lo) and not strict(p,hi),'bad decay interval')
    return dict(gamma_strict_lower=lo,gamma_inclusive_upper=hi,
                normalized_lower=2*len(k)*lo/eps,scope='this chain only')


if __name__=='__main__':
    try:
        need(len(sys.argv)==2,'usage: python3 check.py INPUT.json')
        with open(sys.argv[1],'rb') as f:
            data=f.read(1000001)
        need(len(data)<=1000000,'size cap')
        print(json.dumps(check(json.loads(data,object_pairs_hook=unique)),sort_keys=True,default=str))
    except (OSError,ValueError,IndexError,ArithmeticError,TypeError,RecursionError,KeyError) as exc:
        print('NO CERTIFICATE:',str(exc)[:180],file=sys.stderr)
        sys.exit(1)
