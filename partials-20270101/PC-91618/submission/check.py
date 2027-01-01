"""PC-91618. Certify a lower bound on a clamped-disk frequency gap."""
from fractions import Fraction as Q
from math import isqrt
import sys,json

def require(test,msg):
    if not test: raise ValueError(msg)

def unique(pairs):
    d=dict(pairs)
    require(len(d)==len(pairs),"duplicate key")
    return d

# Closed intervals in units of 2^-96. Every operation is outward rounded.
S=1<<96
def plus(a,b):return a[0]+b[0],a[1]+b[1]
def minus(a,b):return a[0]-b[1],a[1]-b[0]
def mul(a,b):
    p=[x*y for x in a for y in b]
    return min(p)//S,-(-max(p)//S)
def inv(a):
    require(a[0]>0,"division enclosure")
    return S*S//a[1],-(-S*S//a[0])
def upper(a):return max(abs(a[0]),abs(a[1]))
def lower(a):return max(a[0],-a[1],0)
def enclose(x):
    y=S*x
    return y.numerator//y.denominator,-((-y.numerator)//y.denominator)

def on_box(m,k,a,b,depth):
    # Start with the trivial bound at k+depth. Simultaneously enclose
    # I_{m+1}/I_m and I_{k+1}/I_k by downward iteration.
    t=inv((enclose(a)[0],enclose(b)[1]))
    def alpha(j):
        return (2*(j+1)*t[0],2*(j+1)*t[1])
    r=(0,S)
    for j in range(k+depth-1,m-1,-1):
        r=inv(plus(alpha(j),r))
        r=(r[0],min(S,r[1]))
        require(0<=r[0]<=r[1],"invalid ratio enclosure")
        if j==k:rk=r
    u,v=(S,S),(-r[1],-r[0])
    for j in range(m,k):
        u,v=v,minus(mul(alpha(j),v),u)
    floor=lower(plus(v,mul(rk,u)))
    # sqrt(1+r_k^2) sqrt(u^2+v^2) in units S
    ceil=isqrt(2*(upper(u)**2+upper(v)**2))+1
    return Q(floor,ceil)

def certify(c):
    names={'m','k','x_min','gap_num','gap_den','depth','max_splits'}
    require(type(c)is dict and set(c)==names,"fields")
    require(all(type(i) is int and i.bit_length()<=48 for i in c.values()),"integers")
    m,k,A,n,d,h,B=(c[i]for i in ('m','k','x_min','gap_num','gap_den','depth','max_splits'))
    require(0<=m<k<=100000 and k-m<=300,"orders")
    require(A>0 and n>0 and d>0 and 1<=h<=1000 and 0<=B<=8192,"parameters")
    G=Q(n,d)
    X=max(A,m,2)
    T=3*(k*(k+1)-m*(m+1))
    tail=Q(max(X,T),8) if (k-m)%2 else Q(k*k-m*m,24)
    if k-m==1: base=Q(X,8)
    elif k-m==2: base=Q(m+1,54)
    else: base=Q(0)
    splits=boxes=0
    if G>base:
        require(G<=tail,"requested tail bound is too large")
        work=[(Q(X),Q(T))] if X<T else []
        while work:
            a,b=work.pop()
            boxes+=1
            if a*on_box(m,k,a,b,h)>=4*G:continue
            require(splits<B,"subdivision limit reached")
            splits+=1
            mid=(a+b)/2
            work.extend(((a,mid),(mid,b)))
    return dict(m=m,k=k,lower_order_root_x_at_least=A,absolute_frequency_gap_at_least=str(G),boxes=boxes,splits=splits)

def read(raw):
    require(len(raw)<=2048,"input size")
    return json.loads(raw.decode('utf-8'),object_pairs_hook=unique)

if __name__=='__main__':
    try:
        require(len(sys.argv)==2,"usage: python3 check.py example.json")
        with open(sys.argv[1],"rb") as f: out=certify(read(f.read(2049)))
        print(json.dumps(out,sort_keys=True))
    except (ValueError,TypeError,OSError,ArithmeticError,RecursionError) as e:
        print("No certificate:",str(e)[:120],file=sys.stderr)
        sys.exit(1)
