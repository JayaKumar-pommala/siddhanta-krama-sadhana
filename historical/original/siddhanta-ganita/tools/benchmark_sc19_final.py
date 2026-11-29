"""Same native batch boundary, exact labels before timing, pass-only independent validation."""
import hashlib,json,random,statistics,time,sys,platform
from pathlib import Path
from math import gcd
from src.siddhanta_cakra.determination import Determination
from src.siddhanta_cakra.maha import Maha,MODES
from src.prime_classification import is_prime_bounded
from src.siddhanta_cakra.hybrid import HybridCertificate,verify_hybrid
D=Path(__file__).resolve().parents[1]/'shared/dossiers/siddhanta-cakra';dest=D/'cycle-19';dest.mkdir(exist_ok=True)
old=json.loads((D/'cycle-18/benchmark.json').read_text());follow=json.loads((D/'cycle-18/followup.json').read_text());source=json.loads((D/'cycle-11/benchmark.json').read_text())
def decode(v):
 if isinstance(v,dict):return HybridCertificate(v['n'],v['kind'],decode(v['data']))
 if isinstance(v,list):return tuple(map(decode,v))
 return v
arc={}
for row in source['sample']+source['holdout']+source['large']:
 c=row.get('sc11_native',{}).get('certificate')
 if c:arc[int(row['n'])]=decode(c)
chain={int(n):(int(d['q']),int(d['k']),d['witness']) for n,d in follow['new_prime_constructions'].items()}
def check(n):
 if n in arc:return verify_hybrid(arc[n])
 if n in chain:
  q,k,a=chain[n];return n==2*k*q+1 and q*q>n and check(q) and pow(a,n-1,n)==1 and gcd(pow(a,2*k,n)-1,n)==1
 if n<2**64:return is_prime_bounded(n)
 return False
r=random.Random(19019);t=time.perf_counter();a=Determination();setup18=time.perf_counter()-t;t=time.perf_counter();b=Maha();setup19=time.perf_counter()-t
out={'seed':19019,'platform':platform.platform(),'python':sys.version,'setup_seconds':{'sc18':setup18,'sc19':setup19},'bound':10000,'results':{}}
base=['sc18','gmp','exact_mr'];allm=['sc18','chain','split_wheel','split_fused','gmp']
def save():(dest/'final_benchmark.json').write_text(json.dumps(out,indent=2))
def run(name,ns,labels,modes,rounds=5,record=False):
 t=time.perf_counter();enc=a.encode(ns);encoding=time.perf_counter()-t
 if labels is None:labels=bytes(int(v==1) for v in a.run_encoded(enc,'exact_mr_control'))
 times={m:[] for m in modes};answers={};loops=max(1,min(3,10000//len(ns)))
 for i in range(rounds):
  for m in (modes if i%2==0 else modes[::-1]):
   engine=a if m in base else b;mode={'sc18':'rotated_native','gmp':'gmp_control','exact_mr':'exact_mr_control'}.get(m,m)
   t=time.perf_counter()
   for _ in range(loops):answers[m]=engine.run_encoded(enc,mode)
   times[m].append((time.perf_counter()-t)/loops)
 t=time.perf_counter();passed={i for v in answers.values() for i,x in enumerate(v) if x in (1,2)}
 independent={i:check(ns[i]) for i in passed};validation=time.perf_counter()-t
 profiles={}
 for m,v in answers.items():
  fp=[str(ns[i]) for i in passed if v[i] in (1,2) and not independent[i]]
  fn=sum(bool(y) and x not in (1,2) for y,x in zip(labels,v))
  profiles[m]={'seconds':statistics.median(times[m]),'runs':times[m],'passed':v.count(1)+v.count(2),'exact':v.count(1),'candidates':v.count(2),'false_positives':len(fp),'false_positive_examples':fp[:100],'false_negatives':fn,'exact_false':sum(x==1 and not y for x,y in zip(v,labels))}
 h=hashlib.sha256()
 for n in ns:h.update(str(n).encode()+b'\n')
 row={'count':len(ns),'known_primes':sum(labels),'encoding_seconds':encoding,'pass_only_validation_seconds':validation,'independently_checked_union':len(passed),'input_sha256':h.hexdigest(),'profiles':profiles}
 if record:row['inputs']=[{'n':str(n),'prime':bool(y)} for n,y in zip(ns,labels)]
 out['results'][name]=row;save();print(name,len(ns),sum(labels),[(m,round(v['seconds']*1000,3),v['false_positives'],v['false_negatives']) for m,v in profiles.items()],flush=True)
run('dense_1m',list(range(2,1000001)),None,['sc18','split_wheel','gmp','exact_mr'])
for name in ('mixed_64bit','adversarial','large_certified_and_products','archive_primes'):
 rows=old['results'][name]['inputs'];ns=[int(v['n']) for v in rows];labels=[v['prime'] for v in rows]
 run(name,ns,labels,allm+(['exact_mr'] if max(ns)<2**64 else []))
ns=[];labels=[]
for n in chain:ns.extend([n,n*n,n*10007,n*1000000007]);labels.extend([1,0,0,0])
run('large_structured',ns,labels,allm,record=True)
ns=[];witnesses={}
for k in range(50000,1000000):
 fs=(6*k+1,12*k+1,18*k+1)
 if all(is_prime_bounded(x) for x in fs):
  n=fs[0]*fs[1]*fs[2];ns.append(n);witnesses[str(n)]=fs
  if len(ns)==1500:break
out['fresh_carmichael_factors']=witnesses
run('fresh_carmichael',ns,[0]*len(ns),allm,record=True)
for name,odd in [('random_u64',False),('random_odd_u64',True)]:
 ns=[r.getrandbits(64)|(1 if odd else 0) for _ in range(1000000)]
 run(name,ns,None,['sc18','chain','split_wheel','split_fused','gmp','exact_mr'],rounds=5)
n=int(follow['prior_unresolved_200_digit']['n']);out['unknown_200_digit']={'n':str(n),'sc18':a.run([n],'rotated_native')[0],**{m:b.run([n],m)[0] for m in MODES},'exact_validation':False};import sympy as sp;t=time.perf_counter();out['unknown_200_digit']['independent_sympy_screen']=bool(sp.isprime(n));out['unknown_200_digit']['validation_seconds']=time.perf_counter()-t;save();a.close();b.close()
