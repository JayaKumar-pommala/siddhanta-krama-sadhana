"""Machine-word representation control, plus new independently checkable large primes.
Construct Pocklington inputs offline; verification only after passed results.
"""
import json,time,random,statistics,sys
from pathlib import Path
from math import gcd,isqrt
import sympy as sp
from src.siddhanta_cakra.determination import Determination
from src.siddhanta_cakra.hybrid import HybridCertificate,verify_hybrid
from src.prime_classification import is_prime_bounded
R=Path(__file__).resolve().parents[1];D=R/'shared/dossiers/siddhanta-cakra';d=D/'cycle-18';j=json.loads((d/'benchmark.json').read_text());r=random.Random(18181)
def decode(v):
 if isinstance(v,dict):return HybridCertificate(v['n'],v['kind'],decode(v['data']))
 if isinstance(v,list):return tuple(map(decode,v))
 return v
source=json.loads((D/'cycle-11/benchmark.json').read_text());arc={}
for row in source['sample']+source['holdout']+source['large']:
 c=row.get('sc11_native',{}).get('certificate')
 if c:arc[int(row['n'])]=decode(c)
# Fresh exact structured validation inputs. For each target d, q is a proven
# parent > sqrt(n); choose k at desired magnitude and screen offline.
q=max(arc);chain={};generated={};
for digits in (190,350,500,900):
 lo=(10**(digits-1)+2*q-1)//(2*q);hi=min((10**digits-2)//(2*q),(q*q-2)//(2*q))
 assert lo<=hi,(digits,len(str(q)))
 attempts=0;t=time.perf_counter()
 while True:
  k=r.randrange(lo,hi+1);n=2*k*q+1;attempts+=1
  if not sp.isprime(n):continue
  for a in range(2,65):
   if pow(a,n-1,n)==1 and gcd(pow(a,(n-1)//q,n)-1,n)==1:break
  else:continue
  break
 chain[n]=(q,k,a);generated[str(n)]={'digits':digits,'q':str(q),'k':str(k),'witness':a,'generation_attempts':attempts,'generation_seconds':time.perf_counter()-t};q=n
 print('generated',digits,attempts,flush=True)
def check(n):
 if n in arc:return verify_hybrid(arc[n])
 if n not in chain:return False
 q,k,a=chain[n]
 return n==2*k*q+1 and q*q>n and check(q) and pow(a,n-1,n)==1 and gcd(pow(a,2*k,n)-1,n)==1
vals=[]
for n,(q,k,a) in chain.items():vals.extend([(n,1),(n*n,0),(n*10007,0),(n*int(sp.nextprime(r.randrange(10**16,10**17))),0)])
# Include the prior unresolved general 200-digit candidate separately, without
# assigning an exact label. Its passing classification is independently screened.
unknown=next(int(v['n']) for v in source['large'] if v['digits']==200)
e=Determination();out={'seed':18181,'new_prime_constructions':generated,'comparisons':{}}
for name in ('dense_1m','mixed_64bit','adversarial','large_certified_and_products','archive_primes','new_large_structured'):
 if name=='dense_1m':
  nums=list(range(2,1000001));labels=None
 elif name=='new_large_structured':nums,labels=zip(*vals)
 else:
  rows=j['results'][name]['inputs'];nums=[int(v['n']) for v in rows];labels=[v['prime'] for v in rows]
 enc=e.encode(nums);modes=['rotated_directional','rotated_native','gmp_control'];times={m:[] for m in modes};answers={}
 for i in range(7):
  for m in (modes if i%2==0 else modes[::-1]):
   loops=1 if len(nums)>1000 else 5;t=time.perf_counter()
   for _ in range(loops):answers[m]=e.run_encoded(enc,m)
   times[m].append((time.perf_counter()-t)/loops)
 assert answers['rotated_native']==answers['rotated_directional']
 result={}
 for m in modes:
  a=answers[m];passed=[i for i,v in enumerate(a) if v in (1,2)];t=time.perf_counter()
  if name=='dense_1m':
   # Known dense labels computed before benchmark in primary run; manual
   # check only passing entries via exact bounded MR.
   bad=[nums[i] for i in passed if not is_prime_bounded(nums[i])];fn=78498-len(passed)+len(bad)
  elif name=='new_large_structured':bad=[nums[i] for i in passed if not check(nums[i])];fn=sum(y and v not in (1,2) for y,v in zip(labels,a))
  else:
   bad=[nums[i] for i in passed if not labels[i]];fn=sum(y and v not in (1,2) for y,v in zip(labels,a))
  result[m]={'seconds':statistics.median(times[m]),'runs':times[m],'passed':len(passed),'exact':a.count(1),'candidates':a.count(2),'false_positives':len(bad),'false_negatives':fn,'validation_seconds':time.perf_counter()-t}
 print(name,[(m,round(v['seconds']*1000,3),v['false_positives'],v['false_negatives']) for m,v in result.items()],flush=True)
 out['comparisons'][name]={'count':len(nums),'profiles':result}
(d/'followup.json').write_text(json.dumps(out,indent=2));print('unknown',len(str(unknown)),list(e.run([unknown],'rotated_native')),bool(sp.isprime(unknown)),flush=True);out['prior_unresolved_200_digit']={'n':str(unknown),'sc_result':e.run([unknown],'rotated_native')[0],'sympy_probable_prime':bool(sp.isprime(unknown)),'exact_validation':False};(d/'followup.json').write_text(json.dumps(out,indent=2))
