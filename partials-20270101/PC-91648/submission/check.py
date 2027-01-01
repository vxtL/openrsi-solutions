"""Exact local clocks, full enumeration, and rational penalty verification."""
import json
from math import gcd
from itertools import product
from functools import lru_cache
from fractions import Fraction as F
from hashlib import sha256

def require(predicate):
    if not predicate:
        raise ValueError('certificate condition failed')

def profile(word):
    turns=[a!=b for a,b in zip(word,word[1:])]
    return sum(turns),sum(a!=b for a,b in zip(turns,turns[1:]))

def probability(word):
    require(word and set(word)<=set('EN'))
    m,n=word.count('E')+1,word.count('N')+1
    pts=[(0,0)]
    for step in word:
        x,y=pts[-1]
        pts.append((x+(step=='E'),y+(step=='N')))
    path=set(pts)
    # At most one enabled target vertex. Total rate is 3a or 3a+1.
    scale=1
    for a in range(1,3*min(m,n)+1):
        if a%3!=2:
            scale=scale*a//gcd(a,scale)

    @lru_cache(None)
    def walk(h):
        # Heights in columns x. The most recent completion enabling a
        # target cell has to be its designated predecessor in the word.
        enabled=[(x,y) for x,y in enumerate(h)
                 if y<n and (x==0 or h[x-1]>y)]
        if not enabled:
            require(all(y==n for y in h))
            return 1
        rates=[1 if v in path else 3 for v in enabled]
        total=sum(rates)
        require(scale%total==0)
        val=0
        for (x,y),rate in zip(enabled,rates):
            if pts[x+y]!=(x,y):
                if (x+1,y) in path and h[x+1]==y:
                    continue
                if (x,y+1) in path and (x==0 or h[x-1]>y+1):
                    continue
            val+=rate*walk(h[:x]+(y+1,)+h[x+1:])
        return (scale//total)*val
    result=F(walk((0,)*m),scale**(m*n))
    walk.cache_clear()
    return result

def penalty_ok(prob,k,h,beta=F(149,150),eta=F(239,250)):
    return (prob/F(3,4)**k)**36 <= beta**(40*k)*eta**(45*h)

def all_words(length):
    for letters in product("EN",repeat=length):
        yield ''.join(letters)

def table():
    ans={}
    for word in all_words(10):
        p=probability(word)
        k,h=profile(word)
        require(0<p<=1 and penalty_ok(p,k,h))
        ans[word]=p
    for w,p in ans.items():
        require(ans[w[::-1]]==p==ans[w.translate(str.maketrans('EN','NE'))])
    require(len(ans)==1024)
    return ans

def report():
    tab=table()
    rows=[[w,p.numerator,p.denominator] for w,p in tab.items()]
    print("All 1024 words passed. SHA-256 of compact JSON rows",
          sha256(json.dumps(rows,separators=(',',':')).encode()).hexdigest())
    def score(w):
        k,h=profile(w)
        return (tab[w]/F(3,4)**k)**36/(F(149,150)**(40*k)*F(239,250)**(45*h))
    worst=max((w for w in tab if profile(w)[0]),key=score)
    require(score(worst)<1)
    print("Largest powered ratio (nonstraight), rounded for display",worst,float(score(worst)))
    for w in ["EN"*5,"ENEENEENEN"]:
        print(w,profile(w),tab[w])
    # Stress the margins of the certificate, each overclaim must fail.
    w='EN'*5
    require(not penalty_ok(tab[w],*profile(w),beta=F(993,1000)))
    w='ENEENEENEN'
    require(not penalty_ok(tab[w],*profile(w),eta=F(955,1000)))
    print('Two stricter candidate penalties rejected.')
if __name__=='__main__':
    report()
