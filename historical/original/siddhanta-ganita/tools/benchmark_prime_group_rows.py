"""Isolate generation of full-group rows; compare exact products across methods."""
from src.prime_group_products import group_product_row
from statistics import median
from time import perf_counter
from pathlib import Path
import json,sys
if __name__=='__main__':
    N=int(sys.argv[1]) if len(sys.argv)>1 else 10**6;r={}
    for m in (1,2,4,8,16):
        count=(N+1)//(30*m);ref=group_product_row(m,count,'paired');r[str(m)]={}
        for method in ('paired','horner','differences'):
            times=[]
            for _ in range(3):
                t=perf_counter();a=group_product_row(m,count,method);times.append(perf_counter()-t);assert a==ref
            r[str(m)][method]={'times':times,'median_seconds':median(times),'complete_groups':count}
        print(m,r[str(m)],flush=True)
    Path('data/prime_group_row_generation.json').write_text(json.dumps({'divisor_bound':N,'repetitions':3,'results':r,'note':'Only full-group row generation, including offset/coefficients and finite-difference initialization; excludes tree and final partial group. All rows matched direct pairing.'},indent=2)+'\n')
