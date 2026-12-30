"""Check special fibres and the univariate exceptional cases in characteristic 23."""
from geometry_regular import P, poly, stride, inv, p, deg, germ, gcd, elim
T,U,V,S,W,Z,M,N=[P({s:1}) for s in stride]
def tr(f):
    return P({m:c for m,c in poly(f).items() if deg(m,0)+3*(deg(m,1)+deg(m,2))<=6 and deg(m,3)+3*(deg(m,4)+deg(m,5))<=6})
def swap(f):
    return P({(m>>36)+((m%(1<<36))<<36):c for m,c in f.items()})
def tensor(y,v):
    z=swap(y)
    w=swap(v)
    d=tr(1+T*S+y*z+16*v*w)
    n=tr(1+T*T+y*y+16*v*v)
    K=tr(32*tr(d*d)*d-12*tr(d*n)*swap(n))
    def row(f,i):return f.c(0,i).c(1,0).c(2,0)
    for i in range(3):
        a=row(K,i)
        assert a[i*stride[3]]==[20,84%23,9][i]
        K-=a*swap(a)*inv(a[i*stride[3]])
    return K
def multigen():
    # Compute V by fixed point iteration in the truncated ring, use no stored expansion.
    G=tensor(T*T+U,V)
    e=swap(G.c(0,0).c(1,1).c(2,0)+G.c(0,0).c(1,0).c(2,1))
    assert e[stride[2]]==10 and e[stride[1]]==13
    def ev(f,x):
        return tr(sum(f.c(2,i)*x**i for i in range(f.d(2)+1)))
    w=P()
    for i in range(7):w=tr(w-inv(10)*ev(e,w))
    assert not ev(e,w)
    assert w==U+19*T**4+19*T**6+12*T*T*U+10*U**2
    D=tensor(T*T+U,w)
    assert not D.c(0,0).c(1,1)
    a=swap(D.c(0,3).c(1,0))
    assert a==6*T**5+8*T*U+12*T**3*U
    # Explicit rewrite TU -> 5 T^5, justified by multiplying a by T^2
    assert tr(a*T**2)==8*T**3*U
    def reduceTU(f):
        g=P()
        for m,c in f.items():
            for i in (0,3):
                if deg(m,i)>0 and deg(m,i+1)>0:
                    m+=4*stride[i]-stride[i+1]
                    c*=5
            g+=poly(c)*P({m:1})
        return tr(g)
    D=reduceTU(D)
    vec=[T**4,T**5,T**6,U*U]
    mat=[[13,0,17,10],[0,16,0,0],[17,0,16,21],[10,0,21,16]]
    assert D==sum(x*swap(y)*mat[i][j] for i,x in enumerate(vec) for j,y in enumerate(vec))
    assert tr(D*T*S)==13*T**5*S**5+16*T**6*S**6
    print("C=1 tangent: weighted quotient and residual tensor PASS")
def gramL(y,z,cy,cz):
    A={(i,j):cy*y[i-2]*y[j-2]+cz*z[i-2]*z[j-2] for i in range(2,7) for j in range(2,7)}
    return {(i,j):germ(A,i,j) for i in range(2,7) for j in range(2,7)}
def schur(L,ii):
    H=L[ii,ii];assert H and max(H)==0
    return {(i,j):v-L[i,ii]*L[ii,j]*inv(H[0]) for (i,j),v in L.items()}
def zero_z3():
    for cy in (1,5):
        L=gramL([1,0,T,U,V],[0,0,S,W,Z],cy,1)
        if cy==1:
            D=schur(L,2);a,b=D[3,5],D[3,6]
        else:
            D=schur(L,3);a,b=L[2,4],L[2,5]
        def reduce(f):return f.rem(b,1).rem(a,0)
        assert a.monic()==T-(5 if cy==1 else 3)
        assert b.monic()==U
        c=reduce(D[4,4]);d=reduce(D[4,5])
        assert c.monic()==S*S-(9 if cy==1 else 7)
        assert d.monic()==S*W
        assert reduce(D[5,5]).rem(W,4).rem(c,3).monic()==poly(1)
        # Substitute p, w and j first. Keep b^2 free until the last step.
        p0,constant,b2=(5,3,9) if cy==1 else (3,19,7)
        diag=D[5,5].rem(W,4).rem(U,1).rem(T-p0,0)
        assert diag==constant+8*S*S
        assert diag.rem(c.monic(),3)==poly(6)
        print(f'C={cy}, Z3=0, p={p0}, w=j=0: 55 entry {constant}+8*b^2, b^2={b2}, obstruction 6')
def case5():
    # T=A, U=g, V=d, S=k, higher Y coefficients fixed by L2
    L=gramL([1,0,3,0,-6*T-8],[0,1,U,V,S],5,T)
    assert all(not L[2,i] for i in range(2,7))
    def minor(i,j):return L[3,3]*L[i,j]-L[3,i]*L[3,j]
    a,b,c=minor(4,4),minor(4,5),minor(4,6)
    assert a==5*T*T-3*T*U*U-8*T-2
    assert b==T*U*(5*T-3*V-9)
    # Separate U!=0. Only T,U assumed nonzero.
    def reduce(f):
        return elim(b,elim(c,f,3),2).strip([T,U]).rem(a,1).strip([T,U])
    s=reduce(minor(5,5))
    t=reduce(minor(5,6))
    assert gcd(s,t).monic()==T-4
    assert a.rem(T-4,0).monic()==U*U
    # U=0
    assert a.rem(U,1).monic()==(T-4)*(T-16)
    for A,i,j,m,n in [(4,3,5,4,5),(16,4,6,3,5)]:
        H={q:r.rem(U,1).rem(T-A,0) for q,r in L.items()}
        assert not H[i,i]
        r=H[i,j].monic()
        assert r==V-(19 if A==4 else 21)
        d=schur(H,m)[n,n].rem(r,2)
        assert d==poly(12 if A==4 else 16)
        print('C 5, z3!=0, g=0, A',A,'obstruction',d.vec())
def case1():
    # Eliminate via exact linear residuals. T=u !=0, U=v, V=g, S=w, W=h, Z=d, M=k.
    D=schur(gramL([1,T,U,S,Z],[0,T,V,W,M],1,16),2)
    assert D[3,4]==10*T*(V-U)+2*T
    assert D[4,4]==10*V**2-10*U**2-2*T**2+11*U-9
    # N represents 1/u. Monic substitutions leave each D entry at its original scale.
    solved={}
    def direct(f):
        for j,x in solved.items():
            f=f.rem(P({stride[j]:1})-x,j)
        return f.split(T*N-1)[1]
    pivots=[]
    for i,j in [(4,1),(5,3),(6,5)]:
        a=direct(D[3,i])
        assert a.d(j+1)==1 and a.c(j+1,1)==10*T
        solved[j+1]=direct(-a.c(j+1,0)*inv(10)*N)
        assert solved[j+1].d(j)==1 and solved[j+1].c(j,1)==poly(1)
        b=direct(D[4,i])
        if i==4:assert b==7*U-2*T**2-4
        assert b.d(j)==1 and b.c(j,1)==poly(7 if i==4 else 7*inv(2))
        pivots.append(b.c(j,1)[0])
        solved[j]=-b.c(j,0)*inv(pivots[-1])
        solved[j+1]=direct(solved[j+1])
    assert solved=={1:17+20*T**2, 2:3+20*T**2,
                    3:10*N+18*T+9*T**3, 4:5*N+14*T+9*T**3,
                    5:16*N**2+9+6*T**2+19*T**4, 6:8*N**2+6+5*T**2+19*T**4}
    assert direct(T**2*D[5,5])==17*T**4+12*T**2+9
    assert direct(T**3*D[5,6])==12*T**6+19*T**4+17*T**2+19
    print('C 1, z3!=0, direct pivots for v, w, d modulo 23',pivots)
    relations=[]
    def red(f):
        for r,j in sorted(relations,key=lambda item:item[1],reverse=True):
            if f and f.d(j)>0:f=elim(r,f,j).strip([T])
        return f
    for i,j,l in [(3,4,2),(4,4,1),(3,5,4),(4,5,3),(3,6,6),(4,6,5)]:
        r=red(D[i,j]).strip([T])
        assert r.d(l)==1 and r.c(l,1).strip([T]).monic()==poly(1)
        relations.append((r,l))
    r,s=red(D[5,5]),red(D[5,6])
    assert gcd(r,s).monic()==poly(1)
    print('C 1, z3!=0, normalized obstructions',r.monic().vec(),s.monic().vec())
if __name__=='__main__':
    multigen()
    zero_z3()
    case5()
    case1()
    print("PASS")
