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


D=2**152
def exp_minus(a):
    # Alternating Taylor bounds, then repeated squaring outwards.
    k=0
    while a>1:
        a/=2
        k+=1
    s=t=F(1)
    for i in range(1,39):
        t*=-a/i
        s+=t
    l=max(0,math.floor((s-t)*D));h=min(D,math.ceil(s*D))
    for _ in range(k):
        l=l*l//D
        h=(h*h+D-1)//D
    return l,h

def estimate(x,t,N):
    if t==1:return F(0),F(0)
    a,b=x/t,x*t
    d=(b-a)/2
    (al,ah),(bl,bh)=exp_minus(a),exp_minus(b)
    need(ah<D,'insufficient exponential precision')
    A=B=C=E=D
    L=H=0
    for j in range(1,N+1):
        A=A*al//D;B=(B*ah+D-1)//D
        C=C*bl//D;E=(E*bh+D-1)//D
        u=d*j
        p=(u-1)/(u*u);q1=(u+1)/(u*u)
        L+=math.floor(min(p*A,p*B)+q1*C)
        H+=math.ceil(max(p*A,p*B)+q1*E)
    rem=F(B*ah,D*(D-ah))
    return F(L,D),F(H,D)+rem

def check(a):
    fields(a,'lines points terms')
    need(type(a['lines']) is list and 1<=len(a['lines'])<=16)
    need(type(a['points']) is list and 3<=len(a['points'])<=39 and len(a['points'])%2==1)
    lines=[tuple(map(q,arr(v,2))) for v in a['lines']]
    need(all(x>0 and c>0 for x,c in lines))
    need(all(x<y for (x,_),(y,_) in zip(lines,lines[1:])))
    t=list(map(q,a['points']))
    need(t[0]>=1 and all(x<y for x,y in zip(t,t[1:])))
    N=integer(a['terms'],1,10000)
    need(len(t)*len(lines)*N<=120000)
    vals=[]
    for v in t:
        bounds=[(c,estimate(x,v,N)) for x,c in lines]
        vals.append([sum(c*b[i] for c,b in bounds) for i in (0,1)])
    gaps=[vals[i][0]-max(vals[i-1][1],vals[i+1][1]) for i in range(1,len(t),2)]
    need(min(gaps)>0,'peak not certified')
    return dict(strict_maxima_at_least=len(gaps),violates=len(gaps)>len(lines))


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
