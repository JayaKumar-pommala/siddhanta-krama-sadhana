"""Run with PYTHONPATH pointing to the Cycle 23 repository root.
This is a candidate-order preparation experiment, not a primality prover.
"""
import argparse,csv,json,time,statistics
from pathlib import Path
from math import prod,gcd
from src.prime_expanded_elliptic import DISCRIMINANTS, expanded_orders
from src.prime_elliptic_certificates import elliptic_order_bound,_probable
from src.prime_classification import primes_through

def main():
    p=argparse.ArgumentParser();p.add_argument('cycle23_benchmark',type=Path);p.add_argument('--out',type=Path,default=Path('.'));a=p.parse_args();a.out.mkdir(parents=True,exist_ok=True)
    data=json.loads(a.cycle23_benchmark.read_text())
    t=time.perf_counter();ps=list(primes_through(100000));blocks=[prod(ps[i:i+128]) for i in range(0,len(ps),128)];prep=time.perf_counter()-t
    orders=[]
    for row in data['sample']:
        n=int(row['n']);orders.extend((n,D,m) for D in DISCRIMINANTS for m in expanded_orders(n,D))
    def direct(m):
        for p in ps:
            while m%p==0:m//=p
        return m
    def grouped(m):
        for P in blocks:
            g=gcd(m,P)
            while g>1:m//=g;g=gcd(m,g)
        return m
    def scan(f,cache=False):
        c={};out=[]
        for n,D,m in orders:
            key=(n,m)
            if not cache:out.append(f(m));continue
            if key not in c:c[key]=f(m)
            out.append(c[key])
        return out
    timings={};ref=None
    for label,f,cache in [('direct',direct,False),('grouped',grouped,False),('grouped_deduplicated',grouped,True)]:
        ts=[]
        for _ in range(3):
            t=time.perf_counter();r=scan(f,cache);ts.append(time.perf_counter()-t)
        if ref is None:ref=r
        assert ref==r
        timings[label]={'seconds':ts,'median_seconds':statistics.median(ts)}
    rows=[]
    for (n,D,m),q in zip(orders,ref):
        rows.append({'n':str(n),'D':D,'order':str(m),'trace':str(n+1-m),'small_factor_product':str(m//q),'residual':str(q),'above_bound':elliptic_order_bound(n)<q<n,'eligible_probable_child':elliptic_order_bound(n)<q<n and _probable(q)})
    with (a.out/'curve_order_chart.csv').open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
    summary={'inputs':len(data['sample']),'order_entries':len(rows),'distinct_parent_order_pairs':len(set((n,m) for n,D,m in orders)),'prime_cutoff':100000,'block_size':128,'blocks':len(blocks),'prep_seconds':prep,'timings':timings,'eligible_probable_child_rows':sum(r['eligible_probable_child'] for r in rows),'inputs_with_eligible_child':len(set(r['n'] for r in rows if r['eligible_probable_child'])),'exact_residual_discrepancies':0,'scope':'top-level orders only; no curve generation, recursive proofs or primality certificate timing. Direct control strips all primes through bound, without Cycle 23 early termination.'}
    (a.out/'benchmark.json').write_text(json.dumps(summary,indent=2)+'\n');print(json.dumps(summary,indent=2))
if __name__=='__main__':main()
