"""Fixed labels before timing; independent checks on passed inputs only.
Same native batch ABI, five warm rounds. Encoding and setup separate."""
import json, random, time, statistics, platform, sys
from pathlib import Path
from math import isqrt,prod,gcd
import sympy as sp
from src.siddhanta_cakra.determination import Determination,MODES,shared_support
from src.prime_classification import is_prime_bounded,primes_through
from src.siddhanta_cakra.hybrid import HybridCertificate,verify_hybrid
R=Path(__file__).resolve().parents[1];D=R/'shared/dossiers/siddhanta-cakra';rng=random.Random(18017)
def decode(v):
 if isinstance(v,dict):return HybridCertificate(v['n'],v['kind'],decode(v['data']))
 if isinstance(v,list):return tuple(map(decode,v))
 return v
j=json.loads((D/'cycle-11/benchmark.json').read_text());archive={}
for row in j['sample']+j['holdout']+j['large']:
 v=row.get('sc11_native',{});c=v.get('certificate')
 if c and verify_hybrid(decode(c)):archive[int(row['n'])]=decode(c)
lim=1000000;flags=bytearray(b'\x01')*(lim+1);flags[:2]=b'\0\0'
for p in range(2,isqrt(lim)+1):
 if flags[p]:flags[p*p::p]=b'\0'*((lim-p*p)//p+1)
small=list(range(2,lim+1));slabels=bytes(flags[2:]);medium=[]
for _ in range(2500):
 p=int(sp.nextprime(rng.randrange(10**7,10**9)));q=int(sp.nextprime(rng.randrange(10**7,10**9)))
 medium.extend([(p,1),(p*q,0),(p*p,0),(rng.randrange(10**12,10**18),None)])
medium=[(n,int(is_prime_bounded(n)) if y is None else y) for n,y in medium];rng.shuffle(medium)
hard=[];factors={}
for k in range(200,50000):
 a,b,c=6*k+1,12*k+1,18*k+1
 if all(is_prime_bounded(z) for z in (a,b,c)):
  n=a*b*c;hard.append((n,0));factors[str(n)]=[a,b,c]
  if len(hard)>=500:break
for n in (3215031751,2152302898747,3474749660383,341550071728321,3825123056546413051,318665857834031151167461,3317044064679887385961981):
 fac=sp.factorint(n);assert sum(fac.values())>1;hard.append((n,0));factors[str(n)]=[int(p) for p,e in fac.items() for _ in range(e)]
large=[]
for n in archive:
 large.extend([(n,1),(n*n,0),(n*10007,0),(n*int(sp.nextprime(rng.randrange(10**9,10**10))),0)])
aps=list(archive)
for i,n in enumerate(aps):large.append((n*aps[(i+1)%len(aps)],0))
rng.shuffle(large)
data={'dense_1m':(small,slabels),'mixed_64bit':tuple(zip(*medium)),'adversarial':tuple(zip(*hard)),'large_certified_and_products':tuple(zip(*large)),'archive_primes':(aps,[1]*len(aps))}
start=time.perf_counter();engine=Determination(10000);setup=time.perf_counter()-start
out={'platform':platform.platform(),'python':sys.version,'seed':18017,'bound':10000,'setup_seconds':setup,'results':{},'factor_witnesses':factors,'archived_certified_primes':list(map(str,aps))}
for name,(vals,labels) in data.items():
 t=time.perf_counter();enc=engine.encode(vals);encoding=time.perf_counter()-t
 results={};repeats=5
 for mode in MODES:
  if mode=='exact_mr_control' and max(vals)>=3317044064679887385961981:continue
  times=[];r=None;loops=max(1,min(20,10000//len(vals)))
  for _ in range(repeats):
   t=time.perf_counter()
   for i in range(loops):r=engine.run_encoded(enc,mode)
   times.append((time.perf_counter()-t)/loops)
  t=time.perf_counter();passed=[i for i,v in enumerate(r) if v in (1,2)]
  if name=='dense_1m':ind=[bool(flags[vals[i]]) for i in passed]
  elif name=='adversarial':ind=[prod(factors[str(vals[i])])!=vals[i] for i in passed] # explicit nontrivial products, all are composite
  elif name=='mixed_64bit':ind=[is_prime_bounded(vals[i]) for i in passed]
  else:ind=[verify_hybrid(archive[vals[i]]) if vals[i] in archive else False for i in passed]
  validtime=time.perf_counter()-t;false=[str(vals[i]) for i,y in zip(passed,ind) if not y]
  fn=sum(bool(y) and v not in (1,2) for y,v in zip(labels,r));exactfalse=sum(v==1 and not y for y,v in zip(labels,r))
  results[mode]=dict(seconds=statistics.median(times),runs=times,exact=r.count(1),candidates=r.count(2),composites=r.count(0),passed=len(passed),false_positives=len(false),false_positive_examples=false[:30],false_negatives=fn,false_exact=exactfalse,validation_seconds=validtime,loops=loops)
  print(name,mode,round(results[mode]['seconds']*1000,4),len(passed),len(false),fn,flush=True)
 out['results'][name]=dict(count=len(vals),primes=sum(labels),encoding_seconds=encoding,profiles=results)
 if name!='dense_1m':out['results'][name]['inputs']=[{'n':str(n),'prime':bool(y)} for n,y in zip(vals,labels)]
 (D/'cycle-18').mkdir(exist_ok=True);(D/'cycle-18/benchmark.json').write_text(json.dumps(out,indent=2))
vals=[n for n,y in large];P=prod(primes_through(10000));times={}
for name,fn in [('individual',lambda:[gcd(n,P) for n in vals]),('shared',lambda:shared_support(vals,P))]:
 rr=[]
 for _ in range(7):
  t=time.perf_counter();r=fn();rr.append(time.perf_counter()-t)
 assert r==[gcd(n,P) for n in vals];times[name]=statistics.median(rr)
out['shared_support']=times;
rr=[]
for _ in range(7):
 t=time.perf_counter();f=bytearray(b'\x01')*(lim+1);f[:2]=b'\0\0'
 for p in range(2,isqrt(lim)+1):
  if f[p]:f[p*p::p]=b'\0'*((lim-p*p)//p+1)
 rr.append(time.perf_counter()-t)
assert f==flags
out['dense_sieve_control_seconds']=statistics.median(rr);(D/'cycle-18/benchmark.json').write_text(json.dumps(out,indent=2));print('shared',times,flush=True)
