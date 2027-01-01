"""Signed, fixed-label PC-91656 instance verifier. Python 3.9+."""
import sys,json

def require(value):
    if not value:
        raise ValueError("bad certificate")
def unique(pairs):
    obj=dict(pairs)
    require(len(obj)==len(pairs))
    return obj

def parse(raw):
    require(len(raw)<=1600000)
    return json.loads(raw.decode("utf-8"),object_pairs_hook=unique)

def simulate(n,layers,locals_):
    require(type(n) is int and 1<=n<=64)
    require(type(layers) is list and len(layers)<=5*n)
    require(type(locals_) is list and len(locals_)==len(layers)+1)
    for group in locals_:
        require(type(group) is list and len(group)==n)
        for w in group:
            require(type(w) is str and len(w)<=20 and not set(w)-set("HS"))
    for layer in layers:
        require(type(layer) is list and 1<=len(layer)<=n//2)
        used=set()
        for pair in layer:
            require(type(pair) is list and len(pair)==2)
            c,t=pair
            require(all(type(i) is int and 0<=i<n and i not in used for i in pair))
            require(abs(c-t)==1)
            used.update(pair)
    result=[]
    for j in range(2*n):
        x,z=[0]*n,[0]*n
        (z if j%2 else x)[j//2]=1
        phase=0 # i^phase X^x Z^z
        for k,words in enumerate(locals_):
            for i,word in enumerate(words):
                for g in word:
                    if g=="H":
                        phase+=2*x[i]*z[i]
                        x[i],z[i]=z[i],x[i]
                    else:
                        phase+=x[i]
                        z[i]^=x[i]
            if k<len(layers):
                for c,t in layers[k]:
                    x[t]^=x[c]
                    z[c]^=z[t]
        phase=(phase-sum(a*b for a,b in zip(x,z)))%4
        require(phase in (0,2))
        result.append("+-"[phase//2]+"".join("IXZY"[a+2*b] for a,b in zip(x,z)))
    return result

def verify(c):
    require(type(c) is dict and set(c)=={"n","images","locals","layers"})
    images=simulate(c["n"],c["layers"],c["locals"])
    require(images==c["images"])
    return dict(n=c["n"],certified_depth_upper=len(c["layers"]),signed_images=len(images))

if __name__=="__main__":
    try:
        require(len(sys.argv)==2)
        with open(sys.argv[1],"rb") as f:
            print(json.dumps(verify(parse(f.read(1600001))),sort_keys=True))
    except (ValueError,TypeError,OSError,RecursionError):
        print("Rejected",file=sys.stderr)
        sys.exit(1)
