"""Same-input proof and scalar benchmarks. Large candidates are screened only until a certificate verifies."""
import json,time,statistics,platform,argparse
from pathlib import Path
from dataclasses import asdict
from src.prime_expanded_elliptic import ProjectiveBackend,expanded_cm_certificate,DISCRIMINANTS
from src.prime_elliptic_certificates import CM_J,elliptic_mul
from tools.benchmark_prime_elliptic import independent_verify
p=Path('data/prime_expanded_elliptic_benchmark.json')
def run(mode):
 b=ProjectiveBackend();old=json.loads(Path('data/prime_elliptic_certificates_benchmark.json').read_text())['sample'];out=json.loads(p.read_text()) if p.exists() else {'platform':platform.platform(),'python':platform.python_version(),'sample':[],'arithmetic':[],'larger':[],'search_budgets':{'trial_limit':100000,'nodes':128,'rho_evaluations':1000000,'rho_per_order':100000,'depth':40,'point_limit':12,'larger_trial_limit':10000,'larger_nodes':24,'larger_rho_evaluations':0}}
 def save():p.write_text(json.dumps(out,indent=2)+'\n')
 if mode=='sample':
  for row in old[len(out['sample']):]:
   n=int(row['n']);r={'n':str(n),'digits':row['digits'],'cycle22_proved':row['proved']}
   for name,backend,ds,rho in [('affine9',None,tuple(d for d,j in CM_J),0),('projective9',b,tuple(d for d,j in CM_J),0),('projective42',b,DISCRIMINANTS,1000000)]:
    t=time.perf_counter();c,s=expanded_cm_certificate(n,backend=backend,discriminants=ds,trial_limit=100000,max_nodes=128,rho_evaluations=rho);elapsed=time.perf_counter()-t
    r[name]={'proved':c is not None,'seconds':elapsed,**s}
    if c:
     d=asdict(c);t=time.perf_counter();assert independent_verify(d);r[name]['verify_seconds']=time.perf_counter()-t
     if name=='projective42':r['certificate']=d
   out['sample'].append(r);save();print('sample',r['digits'],r['n'][:12],[(k,r[k]['proved'],round(r[k]['seconds'],3)) for k in ('affine9','projective9','projective42')],flush=True)
  out['arithmetic']=[]
  for digits in (40,60,80):
   r=next(r for r in out['sample'] if r['digits']==digits and 'certificate' in r);c=r['certificate'];args=(c['q'],(c['x'],c['y']),c['A'],c['n']);assert elliptic_mul(*args)==b.mul(*args)
   ts=[]
   for f in (elliptic_mul,b.affine_mul,b.mul):
    t=[]
    for _ in range(21):start=time.perf_counter();f(*args);t.append(time.perf_counter()-start)
    ts.append(statistics.median(t))
   out['arithmetic'].append({'digits':digits,'affine_seconds':ts[0],'gmp_affine_seconds':ts[1],'gmp_projective_seconds':ts[2],'ratio':ts[0]/ts[2],'same_gmp_ratio':ts[1]/ts[2]});save()
  print('scalar',out['arithmetic'],flush=True)
 else:
  import sympy
  retry=mode=='101-retry'
  digits=101 if retry else int(mode)
  n=10**100+267 if digits==101 else int(sympy.nextprime(10**(digits-1)+digits))
  t=time.perf_counter();c,s=expanded_cm_certificate(n,backend=b,trial_limit=100000 if retry else 10000,max_nodes=128 if retry else 24,max_depth=40,rho_evaluations=1000000 if retry else 0);elapsed=time.perf_counter()-t
  r={'n':str(n),'digits':digits,'proved':c is not None,'seconds':elapsed,**s}
  if retry:r.update(stage='expanded retry',trial_limit=100000,node_limit=128,rho_limit=1000000)
  if c:
   d=asdict(c);t=time.perf_counter();assert independent_verify(d);r['verify_seconds']=time.perf_counter()-t;r['certificate']=d
  out['larger'].append(r);save();print('larger',digits,r['proved'],round(elapsed,3),s,flush=True)
if __name__=='__main__':
 ap=argparse.ArgumentParser();ap.add_argument('mode');run(ap.parse_args().mode)
