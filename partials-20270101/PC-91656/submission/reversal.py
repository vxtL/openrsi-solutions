"""Search for a short CNOT-only realization of literal wire reversal."""
from collections import deque
from itertools import product
import json

def find(n):
    start=tuple(1<<i for i in range(n))
    target=start[::-1]
    layers=[]
    for choices in product((0,1,-1),repeat=n-1):
        if not any(choices) or any(a and b for a,b in zip(choices,choices[1:])):
            continue
        layers.append([[j,j+1] if a>0 else [j+1,j] for j,a in enumerate(choices) if a])
    q=deque([start])
    path={start:[]}
    while q:
        old=q.popleft()
        if old==target:
            return path[old]
        for moves in layers:
            new=list(old)
            for i,j in moves:
                new[j]^=new[i]
            word=tuple(new)
            if word not in path:
                path[word]=path[old]+[moves]
                q.append(word)

def example(n):
    layers=find(n)
    images=[]
    for j in reversed(range(n)):
        for u in "XZ":
            images.append("+"+"I"*j+u+"I"*(n-1-j))
    return dict(n=n,layers=layers,locals=[[""]*n for _ in range(1+len(layers))],images=images)
if __name__=="__main__":
    for n in [2,3,4]:
        result=example(n)
        print(n,len(result["layers"]),result["layers"])
        if n==4:
            print(json.dumps(result))
