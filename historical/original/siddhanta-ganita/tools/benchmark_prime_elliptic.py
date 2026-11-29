"""Reproduce restricted CM proof search on the unchanged 18 archived inputs.

Different trial-division budgets and arithmetic kernels are reported, not
claimed equal. Independent certificate audit uses right-to-left scalar
multiplication (separate implementation) and the published deterministic
leaf bound. JSON contains full certificates as decimal integers.
"""
import argparse,json,platform,sys,time
from dataclasses import asdict
from pathlib import Path
from math import gcd,isqrt
from src.prime_elliptic_certificates import cm_prime_certificate,verify_elliptic_certificate,EllipticCertificate
from src.prime_classification import EXACT_LIMIT,is_prime_bounded
from src.prime_trace_certificates import shared_budget_certificate


def independent_verify(d):
    """Audit a serialized certificate using a separate affine calculation."""
    n,A,B,x,y,q=(d[k] for k in ('n','A','B','x','y','q'))
    if any(type(v) is not int for v in (n,A,B,x,y,q)) or n<5 or gcd(n,6)!=1:return False
    if not all(0<=v<n for v in (A,B,x,y)) or not 1<q<n:return False
    # Exact radical-free conservative fourth-root bound, via two integer roots.
    h=isqrt(isqrt(n));h+=h**4<n
    if q<=(h+1)**2 or gcd(4*A*A*A+27*B*B,n)!=1 or (y*y-x**3-A*x-B)%n:return False
    child=d['child']
    if q<EXACT_LIMIT:
        if child is not None or not is_prime_bounded(q):return False
    elif child is None or child['n']!=q or not independent_verify(child):return False
    def add(p,r):
        if p is None:return r
        if r is None:return p
        x1,y1=p;x2,y2=r
        if (x2-x1)%n==0:
            if (y2+y1)%n==0:return None
            if y1!=y2:raise ArithmeticError('ambiguous branch')
            top,bot=3*x1*x1+A,2*y1
        else:top,bot=y2-y1,x2-x1
        if gcd(bot,n)!=1:raise ArithmeticError('nonunit')
        l=top*pow(bot,-1,n)%n;xx=(l*l-x1-x2)%n
        return xx,(l*(x1-xx)-y1)%n
    R=None;P=(x,y);k=q
    try:
        while k:
            if k&1:R=add(R,P)
            k//=2
            if k:P=add(P,P)
    except ArithmeticError:return False
    return R is None


def main():
    ap=argparse.ArgumentParser();ap.add_argument('--output',default='data/prime_elliptic_certificates_benchmark.json');args=ap.parse_args()
    root=Path(__file__).resolve().parents[1]
    rows=json.loads((root/'data/prime_trace_certificates_benchmark.json').read_text())['sample'];out=[]
    for row in rows:
        n=int(row['n']);r={'n':str(n),'digits':row['digits']}
        start=time.perf_counter();c,stats=shared_budget_certificate(n,rho_evaluations=300000,trial_limit=10000,dual=True,batched=True)
        r['cycle21']={'proved':c is not None,'seconds':time.perf_counter()-start,**stats}
        start=time.perf_counter();c,stats=cm_prime_certificate(n,trial_limit=10000,max_nodes=48)
        r['cm_10k']={'proved':c is not None,'seconds':time.perf_counter()-start,**stats}
        if c is None:
            start=time.perf_counter();c,stats=cm_prime_certificate(n,trial_limit=100000,max_nodes=96)
            r['cm_100k_retry']={'proved':c is not None,'seconds':time.perf_counter()-start,**stats}
        r['proved']=c is not None
        if c:
            d=json.loads(json.dumps(asdict(c)));assert verify_elliptic_certificate(c)
            start=time.perf_counter();assert independent_verify(d);r['independent_verify_seconds']=time.perf_counter()-start
            r['certificate']=d
            length=1;leaf=d
            while leaf['child'] is not None:leaf=leaf['child'];length+=1
            r['elliptic_steps']=length;r['leaf_prime']=str(leaf['q'])
        else:
            start=time.perf_counter();c,stats=cm_prime_certificate(n,trial_limit=1000000,max_nodes=96)
            r['cm_1m_retry']={'proved':c is not None,'seconds':time.perf_counter()-start,**stats}
            if c:
                r['proved']=True;r['certificate']=asdict(c);assert independent_verify(r['certificate'])
        out.append(r);print(r['digits'],r['n'][:12],r['cycle21']['proved'],r['cm_10k']['proved'],r['proved'],r.get('elliptic_steps'),flush=True)
    result={'platform':platform.platform(),'python':platform.python_version(),'limits':{'cycle21_rho_evaluations':300000,'cycle21_trial_limit':10000,'cm_trial_limits':[10000,100000,1000000],'cm_nodes':[48,96,96],'cm_depth':40,'point_limit':12,'timing':'single measured pass per method and input, includes preparation; independent verification timed separately; not equal budgets'},'sample':out}
    Path(args.output).write_text(json.dumps(result,indent=2)+'\n')
if __name__=='__main__':main()
