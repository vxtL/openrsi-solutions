"""Independent computational-basis and three-wire checks plus rejection controls."""
from check import parse,verify,require
from copy import deepcopy
from pathlib import Path
from reversal import find

def reject(f,x):
    try:f(x)
    except ValueError:return
    raise RuntimeError("accepted corrupted data")

def basis_test(c):
    n=c["n"]
    scale=sum(w.count("H") for row in c["locals"] for w in row)
    amp=None
    for x in range(1<<n):
        state=[0j]*(1<<n)
        state[x]=1
        for k,words in enumerate(c["locals"]):
            for i,word in enumerate(words):
                mask=1<<i
                for g in word:
                    for j in range(1<<n):
                        if j&mask:continue
                        h=j|mask
                        if g=="H":state[j],state[h]=state[j]+state[h],state[j]-state[h]
                        else:state[h]*=1j
            if k<len(c["layers"]):
                for i,j in c["layers"][k]:
                    for h in range(1<<n):
                        if h>>i&1 and not h>>j&1:
                            a=h|(1<<j)
                            state[h],state[a]=state[a],state[h]
        y=int(format(x,"0%db"%n)[::-1],2)
        if amp is None:amp=state[y]
        require(all(v==(amp if i==y else 0) for i,v in enumerate(state)))
        require(amp.real**2+amp.imag**2==1<<scale)

def three():
    # Retain physical Pauli labels, quotient only the ordered local bases.
    start=tuple(frozenset(d<<(2*j) for d in (1,2,3)) for j in range(3))
    seen={start}
    front={start}
    sizes=[]
    while front:
        sizes.append(len(front))
        nxt=set()
        for s in front:
            for k in (0,1):
                for a in s[k]:
                    for b in s[k+1]:
                        # conjugation by exp(i pi (a tensor b)/4)
                        def turn(u,r):
                            return frozenset(v if v==r else v^a^b for v in u)
                        elem=s[:k]+(turn(s[k],a),turn(s[k+1],b))+s[k+2:]
                        if elem not in seen:nxt.add(elem)
        seen.update(nxt)
        front=nxt
    require(sizes==[1,18,153,839,3015,2457,236,1])
    print("unsigned three-wire shells",sizes)
def main():
    three()
    for n in [3,4]:
        c=parse(Path(f"r{n}.json").read_bytes())
        require(verify(c)["certified_depth_upper"]==2*n+1)
        basis_test(c)
        print("reversal",n,"verified on",1<<n,"basis states")
        for edit in ("sign","label","remote","overlap","bool","budget","extra","local"):
            d=deepcopy(c)
            if edit=="sign":d["images"][0]="-"+d["images"][0][1:]
            if edit=="label":d["images"].reverse()
            if edit=="remote":d["layers"][0]=[[0,2]]
            if edit=="overlap":d["layers"][0]=[[0,1],[1,2]]
            if edit=="bool":d["layers"][0]=[[False,1]]
            if edit=="budget":
                for _ in range(6*n):d["layers"].append([[0,1]]);d["locals"].append([""]*n)
            if edit=="extra":d["status"]=True
            if edit=="local":d["locals"][0][0]="T"
            reject(verify,d)
        print("CNOT-only shortest reversal",len(find(n)))
    reject(parse,b'{"n":1,"n":2}')
    print("17 rejection controls passed")
if __name__=="__main__":main()
