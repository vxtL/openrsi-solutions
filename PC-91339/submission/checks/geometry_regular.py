"""Independent verification. Python 3.8+ stdlib only. All arithmetic mod 23."""
p=23
def inv(x):return pow(x,-1,p)
# Packed sparse monomials: 12 bits each, variable index 0 first.
stride=[1<<(12*i) for i in range(8)]
high_bits=sum(2048*m for m in stride)
def deg(m,j):return (m//stride[j])%4096
def poly(a):
    if isinstance(a,P):return a
    return P({0:a%p}) if a%p else P()
class P(dict):
    def __add__(f,g):
        a=f.copy()
        for m,c in poly(g).items():
            u=(a.get(m,0)+c)%p
            if u:a[m]=u
            else:a.pop(m,None)
        return P(a)
    __radd__=__add__
    def __neg__(f):return P({m:p-c for m,c in f.items()})
    def __sub__(f,g):return f+(-g)
    def __rsub__(f,g):return -f+g
    def __mul__(f,g):
        a={}
        g=poly(g)
        if f and g:
            assert all(f.d(j)+g.d(j)<4096 for j in range(8))
        for m,c in g.items():
            for n,d in f.items():
                s=m+n
                assert not (s & high_bits) and (s >> 96)==0
                a[s]=a.get(s,0)+c*d
        return P({m:c%p for m,c in a.items() if c%p})
    __rmul__=__mul__
    def __pow__(f,n):
        a=poly(1)
        while n:
            if n%2:a=a*f
            n//=2
            if n:f=f*f
        return a
    def d(f,j):return max([deg(m,j) for m in f],default=-1)
    def c(f,j,i):return P({m-i*stride[j]:v for m,v in f.items() if deg(m,j)==i})
    def shift(f,j,i):
        assert i>=0 and i+f.d(j)<2048
        return P({m+i*stride[j]:v for m,v in f.items()})
    def rem(f,g,j):
        k=g.d(j);assert k>=0
        h=g.c(j,k)
        while f.d(j)>=k:
            i=f.d(j)
            f=f*h-f.c(j,i)*g.shift(j,i-k)
        return f
    def vec(f,j=0):
        assert all(m==deg(m,j)*stride[j] for m in f)
        return [f.get(i*stride[j],0) for i in range(f.d(j)+1)]
    def split(f,g):
        # Exact multivariate division by one divisor; graded via packed lexicographic order.
        a=P();r=P();l=max(g);h=inv(g[l])
        while f:
            m=max(f)
            if any(deg(m,j)<deg(l,j) for j in range(8)):
                b=P({m:f[m]});f=f-b;r=r+b
            else:
                b=P({m-l:f[m]*h%p});f=f-b*g;a=a+b
        return a,r
    def strip(f,gs):
        assert f
        for g in gs:
            while True:
                a,r=f.split(g)
                if r:break
                f=a
        return f
    def monic(f):return f*inv(f[max(f)]) if f else f
def gcd(f,g,j=0,mod=None):
    while g:f,g=g,f.rem(g,j) if mod is None else f.rem(g,j).rem(mod,0)
    return f
def syl(f,g,j):
    # determinant by subset DP, avoids any division by leading coefficients
    m,n=f.d(j),g.d(j);assert m>=0 and n>=0
    A=[[h.c(j,d+i-k) for k in range(m+n)] for h,d,z in ((f,m,n),(g,n,m)) for i in range(z)]
    dp={0:poly(1)}
    for row in A:
        nx={}
        for mask,v in dp.items():
            for k,h in enumerate(row):
                if not h or (mask>>k)&1:continue
                m1=mask|(1<<k)
                w=h*v
                nx[m1]=nx.get(m1,0)+(-w if bin(mask>>k).count('1')%2 else w)
        dp=nx
    return dp.get((1<<len(A))-1,P())
def germ(G,i,j):
    # Original kernel, not the recurrence in the paper
    R={(0,0):poly(1),(1,1):poly(1),**G}
    n=[sum(r for (a,b),r in R.items() if a+b==l) for l in range(7)]
    z=sum(r*s*R.get((i-a-c,j-b-d),0) for (a,b),r in R.items() for (c,d),s in R.items() if a+c<=i and b+d<=j)
    h=sum(r*n[i-a]*n[j-b] for (a,b),r in R.items() if a<=i and b<=j)
    return 32*z-12*h-144*inv(20)*n[i]*n[j]-144*inv(84)*n[i-1]*n[j-1]
def gram():
    G={}
    t=[0,0,1,b,u,w,v]
    for i,j in sorted(((i,j) for i in range(2,7) for j in range(i,7)),key=sum):
        G[i,j]=G[j,i]=((C-5)*84*t[i]*t[j]-germ(G,i,j))*inv(84)
    return G
def q(i,j):
    return D*G[i,j]-G[2,i]*G[2,j]*G[3,3]-C*G[3,i]*G[3,j]+G[2,3]*(G[2,i]*G[3,j]+G[3,i]*G[2,j])
def evens(f):
    assert all(not deg(m,1)%2 and m<stride[2] for m in f)
    return P({m-deg(m,1)//2*stride[1]:v for m,v in f.items()})
def elim(f,g,j):
    assert f.d(j)==1
    a,d=f.c(j,1),f.c(j,0)
    return sum(g.c(j,i)*(-d)**i*a**(g.d(j)-i) for i in range(g.d(j)+1))
C,b,u,w,v,g,k,t=[P({m:1}) for m in stride]
if __name__=='__main__':
    G=gram()
    E={(i,j):C*G[i,j]-G[2,i]*G[2,j] for i in range(3,7) for j in range(3,7)}
    D=E[3,3]
    assert D==C*(C-1)+5*(C-5)*b*b
    U=[C,C-1,C-5]
    common=P()
    for i,j in [(5,5),(5,6),(6,6)]:
        e=E[4,4]*E[i,j]-E[4,i]*E[4,j]
        for a in (6,5,4):e=elim(E[3,a],e,a-2)
        e=e.rem(D,1).strip(U+[b])
        print("D=0",i,j,e.monic().vec(),flush=True)
        assert e.monic().vec()=={(5,5):[21,10,20,16,22,1],(5,6):[19,10,0,12,6,1],(6,6):[17,3,19,19,12,7,2,1]}[i,j]
        common=gcd(common,e)
    assert common.monic()==poly(1)
    F,H,J,K,L,M=[q(i,j) for i,j in [(4,4),(4,5),(4,6),(5,5),(5,6),(6,6)]]
    a=H.c(3,1)
    assert a==J.c(4,1)==F.c(2,2)*u+F.c(2,1)*inv(2)
    assert F.c(2,2)==5*(C-1)*(C-5)
    h=syl(F,a,2).strip(U+[D])
    assert h.monic()==(2+5*C-2*C*C-5*C**3+(6+8*C)*b*b).monic()
    R=[]
    for P0 in (K,elim(J,L,4),elim(J,M,4)):
        P1=elim(H,P0,3)
        r=evens(syl(F,P1,2).strip(U+[D]))
        print("D!=0 Sylvester",r.d(0),r.d(1),len(r),flush=True)
        R.append(r)
    assert [(r.d(0), r.d(1), len(r)) for r in R] == [(12,4,53),(15,6,76),(22,8,162)]
    # Section 10.3. A common zero of the eliminants need not lift.
    # Specialize at C = -1 and b = 0 without rescaling the input minors.
    def example(f):
        return f.rem(C+1,0).rem(b,1)
    assert example(D)==poly(2)
    assert all(not example(r) for r in R)
    assert example(F)==14*(u-6)**2
    assert not example(H).rem(u-6,2)
    assert example(J).rem(u-6,2)==poly(15)
    print('C=-1, b=0: repeated root u=6, original Q46=15')
    # Compute both direct resultants without preliminary pseudo-division in B.
    S=[syl(R[0],r,1) for r in R[1:]]
    common=gcd(*S).strip(U)
    print("B direct resultants degrees",[s.d(0) for s in S],flush=True)
    assert [s.d(0) for s in S]==[110,150]
    ds=[C-6,C+1,C+5,C*C-11*C-7]
    assert common.strip(ds).monic()==poly(1)
    exponents=[]
    for d in ds:
        i=0
        while not common.rem(d,0):
            common,rest=common.split(d)
            assert not rest
            i+=1
        exponents.append(i)
    assert exponents==[1,4,4,8]
    print('Direct resultant gcd multiplicities',exponents)
    for index,d in enumerate(ds):
        if d.d(0)==2:assert all(d.rem(C-i,0) for i in range(p))
        z=P()
        for r in R:z=gcd(z,r.rem(d,0),1,d)
        assert z.d(1)==[0,2,2,2][index]
        assert z and not (evens(h)**2).rem(z,1).rem(d,0)
        print("factor",d.vec(),"degree",z.d(1),end=' ')
        if z.d(1):
            def red(x):return x.rem(a,2).rem(h,1).rem(d,0)
            j0,k0=red(J),red(K)
            test=red(elim(j0,k0,3))
            print("nonzero obstruction",test.vec(),flush=True)
            assert gcd(test,d).monic()==poly(1)
            assert test.vec()==[[],[3],[2],[17,11]][index]
        else:print()
    print("PASS")
