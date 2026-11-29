"""Derived direction-based CM order preparation. Not a Jyotisha primality rule.
Run standalone on the archived 598-entry CSV; stdlib only.
"""
import csv, json, time, statistics, math
from collections import defaultdict
from pathlib import Path
from math import gcd, prod, isqrt
ROOT=Path(__file__).resolve().parent

def primes(n):
    s=bytearray(b'\1')*(n+1);s[:2]=b'\0\0'
    for p in range(2,isqrt(n)+1):
        if s[p]:s[p*p::p]=b'\0'*((n-p*p)//p+1)
    return [p for p in range(2,n+1) if s[p]]

def strip(m,P):
    g=gcd(m,P)
    while g>1:
        m//=g;g=gcd(m,g)
    return m

def strip_blocks(m,blocks):
    for P in blocks:m=strip(m,P)
    return m

def run():
    data=list(csv.DictReader((ROOT/'curve_order_chart.csv').open()))
    rows=[(int(r['n']),int(r['D']),int(r['order']),int(r['trace']),int(r['residual'])) for r in data]
    orders={(n,m) for n,d,m,t,q in rows}; expected={(n,m):q for n,d,m,t,q in rows}
    pairs=sorted({(n,abs(t)) for n,d,m,t,q in rows}); assert all(n+1-t in {m for nn,m in orders if nn==n} and n+1+t in {m for nn,m in orders if nn==n} for n,t in pairs)
    assert all(n+1-m==t for n,d,m,t,q in rows)
    # Revalidate t^2 - 4N = D v^2 individually before applying exclusion.
    valid=[];bad=[]
    for n,d,m,t,q in rows:
        v2,r=divmod(4*n-t*t,-d)
        if r==0 and v2>=0 and isqrt(v2)**2==v2:valid.append((n,d,m,t,q,isqrt(v2)))
        else:bad.append((n,d,m,t))
    ps=primes(100000);blocks=[prod(ps[i:i+128]) for i in range(0,len(ps),128)]
    # Paired diagonal check, one gcd per block over product of the two current residuals.
    # If g>1, split into each member, then strip all powers of the found factors.
    def straight():return {(n,m):strip_blocks(m,blocks) for n,m in orders}
    def diagonal():
        out={}
        for n,t in pairs:
            a,b=n+1-t,n+1+t
            for P in blocks:
                g=gcd(a*b,P)
                if g>1:
                    a=strip(a,g);b=strip(b,g)
            out[n,n+1-t]=a;out[n,n+1+t]=b
        return out
    # For each valid D, partition prime support into permitted (D QR or divides D) and
    # forbidden (D NR). Exceptions from latter divide N-1; use gcd(N-1,full product)
    # once per parent, regardless of D. Hence can safely remove all exceptional support.
    ds=sorted({d for n,d,m,t,q,v in valid})
    P_all=prod(ps)
    start=time.perf_counter()
    allowed={d:[prod(p for p in ps[i:i+128] if p==2 or d%p==0 or pow(d%p,(p-1)//2,p)==1) for i in range(0,len(ps),128)] for d in ds}
    allowed_prep=time.perf_counter()-start
    exception={n:gcd(n-1,P_all) for n,m in orders}
    # One valid D per order sufficient; choose the tightest by product bit length.
    weights={d:sum(p.bit_length() for p in bl) for d,bl in allowed.items()}
    assoc={}
    for n,d,m,t,q,v in valid:
        if (n,m) not in assoc or weights[d]<weights[assoc[n,m]]:assoc[n,m]=d
    def exclusion():
        return {(n,m):strip_blocks(strip(m,exception[n]),allowed[assoc[n,m]]) if (n,m) in assoc else strip_blocks(m,blocks) for n,m in orders}
    # Test diagonal identities and quadratic exclusion exhaustively on actual entries × prime list.
    checked=hits=violations=excluded=0
    for n,d,m,t,q,v in valid:
        for p in ps:
            if p==2:continue
            c=(n+1)%p;z=t%p
            assert (m%p==0)==(z==c)
            assert ((n+1+t)%p==0)==(z==(-c)%p)
            checked+=1
            if m%p==0:hits+=1
            if (n-1)%p and d%p and pow(d%p,(p-1)//2,p)==p-1:
                excluded+=1
                if m%p==0 or (n+1+t)%p==0:violations+=1
    assert violations==0
    timings={}
    for label,fn in [('straight_grouped',straight),('opposite_pair_grouped',diagonal),('quadratic_exclusion_grouped',exclusion)]:
        ts=[]
        for _ in range(5):
            t=time.perf_counter();got=fn();ts.append(time.perf_counter()-t);assert got==expected
        timings[label]={'seconds':ts,'median_seconds':statistics.median(ts)}
    # number of base GCD calls; actual split/strip overhead not included
    result={'parents':len(set(n for n,m in orders)),'rows':len(rows),'distinct_orders':len(orders),'opposite_pairs':len(pairs),'valid_trace_rows':len(valid),'invalid_trace_rows':len(bad),'prime_cutoff':100000,'prime_count':len(ps),'product_blocks':len(blocks),'direction_checks':checked,'observed_minus_divisor_hits':hits,'quadratic_excluded_cells':excluded,'exclusion_violations':violations,'distinct_orders_with_valid_trace':len(assoc),'straight_base_gcd_calls':len(orders)*len(blocks),'paired_base_gcd_calls':len(pairs)*len(blocks),'exclusion_mask_prep_seconds':allowed_prep,'timings':timings,'residual_discrepancies':0}
    (ROOT/'directional_benchmark.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))
if __name__=='__main__':run()
