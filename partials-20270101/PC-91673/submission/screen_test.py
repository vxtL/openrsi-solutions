"""Independent classification via exhaustive unique factorization in degrees 4 and 8."""
from itertools import product
from screen import screen

def need(x):
    if not x:raise ValueError("field regression")

def divides(a,b):
    # Monic b, integer list representation. Eliminate every term exactly once.
    q=list(a)
    for shift in reversed(range(len(a)-len(b)+1)):
        x=q[shift+len(b)-1]
        for j,v in enumerate(b):
            q[shift+j]=(q[shift+j]-x*v)%3
    return not any(q)

def factor_table(bound):
    out=[]
    for d in range(1,bound+1):
        for lo in product(range(3),repeat=d):
            f=lo+(1,)
            if not any(divides(f,g) for g in out if 2*(len(g)-1)<=d):
                out.append(f)
    return out

def multiply(a,b):
    c=[0]*(len(a)+len(b)-1)
    for j,v in enumerate(b):
        for k,u in enumerate(a):
            c[j+k]=(c[j+k]+v*u)%3
    return tuple(c)

def run():
    factors=factor_table(8)
    need([sum(len(g)==k+1 for g in factors) for k in range(1,9)]==[3,3,8,18,48,116,312,810])
    for d in (4,8):
        known={}
        def visit(lo,a,odd):
            if len(a)==d+1:
                need(a not in known)
                known[a]=bool(odd)
                return
            for j in range(lo,len(factors)):
                g=factors[j]
                if len(a)+len(g)>d+2: break
                visit(j,multiply(a,g),odd^{j} if len(g)%2==0 else odd)
        visit(0,(1,),set())
        need(len(known)==3**d)
        for f,bad in known.items():
            need(screen(list(f))["excluded"]==bad)
        print("degree",d,"all",len(known),"reductions matched, excluded",sum(known.values()))
    for f,bad in [([-43,0,1],True),([900,0,-112,0,1],True),([1681,0,-90,0,1],False),
                  ([0]*64+[1],False),([0]*63+[1,1],True)]:
        need(screen(f)["excluded"]==bad)
    for f in [[1],[],[0,2],[True,1],[0]*65+[1],None,[1.0,0,1]]:
        try:screen(f)
        except ValueError:continue
        raise ValueError("malformed polynomial passed")
    print("quadratic, two biquadratics, degree 64 and schema tests passed")
if __name__=="__main__":run()
