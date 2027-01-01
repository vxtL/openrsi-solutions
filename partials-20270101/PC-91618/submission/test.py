from check import *
from pathlib import Path

def run():
    example=read(Path(__file__).with_name('example.json').read_bytes())
    require(certify(example)['absolute_frequency_gap_at_least']=='5','sample')
    bad=[dict(example,max_splits=0),dict(example,m=54),dict(example,gap_num=100000),
         dict(example,gap_den=0),dict(example,k=True),dict(example,full_solution=True),
         dict(example,x_min=0),dict(example,depth=-1)]
    for item in bad:
        try:certify(item)
        except ValueError:continue
        raise RuntimeError('accepted invalid input')
    try:read(b'{"m":1,"m":2}')
    except ValueError:pass
    else:raise RuntimeError('duplicate')
    print("sample and 9 negative controls passed")
    for m in [0,1,12,9999]:
        for r,n,d in [(1,max(2,m),8),(2,m+1,54)]:
            require(certify(dict(example,m=m,k=m+r,x_min=1,gap_num=n,gap_den=d))['boxes']==0,'analytic')
    print("8 analytic cases passed")
    for bound,lo in [(40,1),(56,41)]:
        count=boxes=0
        for k in range(lo,bound+1):
            for m in range(0,k):
                if lo>1 and (k-m)%2:continue
                item=dict(example,m=m,k=k,x_min=512,gap_num=1,gap_den=10,depth=256,max_splits=512)
                try:result=certify(item)
                except Exception:
                    print('failed',m,k,flush=True)
                    raise
                boxes+=result['boxes']
                count+=1
        print('upper order',lo,bound,'pairs',count,'tested interval nodes',boxes,'gap >= 1/10',flush=True)
if __name__=='__main__':run()
