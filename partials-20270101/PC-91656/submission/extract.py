"""Extract labelled reversal witnesses from the optional orbit distance export."""
from itertools import product,permutations
import sys,json
from check import require,simulate,verify

def canonical(cols,group):
    key=0
    for x,z in cols:
        choices=[]
        for perm in group:
            a,b=perm[x],perm[z]
            choices.append(tuple(sorted((a,b,a^b)))[:2])
        q=min(choices)
        group=[g for g,j in zip(group,choices) if j==q]
        key=(key<<16)+(q[0]<<8)+q[1]
    return key

def act(p,w):
    x,z=p
    for c in reversed(w):
        if c=="H":x,z=z,x
        if c=="S":x^=z
    return x,z
def candidates(cols,j=0):
    if j>=len(cols):
        yield [],[],[]
        return
    for words,edges,after in candidates(cols,j+1):
        yield [""]+words,edges,[cols[j]]+after
    if j+1<len(cols):
        for wl,wr in product(["","H","HS"],["","H","S"]):
            x,a=act(cols[j],wl)
            b,y=act(cols[j+1],wr)
            for words,edges,after in candidates(cols,j+2):
                yield [wl,wr]+words,[[j,j+1]]+edges,[(x^b,a),(b,y^a)]+after

def main(n):
    with open(".dist"+str(n)) as file:
        D={int(x.split()[1]):int(x.split()[2]) for x in file if x.startswith("key ")}
    one=[(0,)+p for p in permutations((1,2,3))]
    group=[[sum(loc[j][x>>(2*j)&3]<<(2*j) for j in range(n)) for x in range(4**n)] for loc in product(one,repeat=n)]
    identity=[(1<<(2*j),2<<(2*j)) for j in range(n)]
    cols=identity[::-1]
    words=[];layers=[]
    for depth in reversed(range(D[canonical(cols,group)])):
        for w,e,trial in candidates(cols):
            if e and D[canonical(trial,group)]==depth:
                words.append([t[::-1].replace("S","SSS") for t in w])
                layers.append(e)
                cols=trial
                break
        else:raise ValueError("missing predecessor")
    final=[next(w for w in ("","H","S","HS","SH","HSH") if act(a,w)==b) for a,b in zip(identity,cols)]
    words.append(final)
    images=simulate(n,layers,words)
    for j in range(n):
        if images[2*j][0]=="-":final[n-1-j]+="SS"
        if images[2*j+1][0]=="-":final[n-1-j]+="HSSH"
    target=["+"+"I"*j+c+"I"*(n-j-1) for j in range(n-1,-1,-1) for c in "XZ"]
    cert=dict(n=n,layers=layers,locals=words,images=target)
    verify(cert)
    print(json.dumps(cert))
if __name__=="__main__":main(int(sys.argv[1]))
