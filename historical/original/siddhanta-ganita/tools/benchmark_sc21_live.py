"""Final SC21 build, separate fresh seed, same raw interface, live order ablation."""
import json,random,time,statistics as S,hashlib,sys,platform
from pathlib import Path
from src.siddhanta_cakra.gati import Gati
from src.siddhanta_cakra.micro import Micro
from src.prime_classification import is_prime_bounded
from math import gcd
D=Path(__file__).resolve().parents[1]/'shared/dossiers/siddhanta-cakra';dest=D/'cycle-21';r=random.Random(21023);g=Gati();m=Micro();out={'seed':21023,'platform':platform.platform(),'python':sys.version,'results':{}}
def save():(dest/'final_benchmark.json').write_text(json.dumps(out,indent=2))
def run(name,ns,labels=None):
 buf=g.pack(ns);labels=bytes(x==1 for x in g.run_buffer(buf,'mr')) if labels is None else bytes(labels)
 modes=['sc20','power','trace','extra_power','extra_trace','live','extra_live','gmp','mr'];times={k:[] for k in modes};answers={};loops=max(1,min(30,50000//len(ns)))
 for turn in range(5):
  for k in (modes if turn%2==0 else modes[::-1]):
   t=time.perf_counter()
   for _ in range(loops):v=m.run_buffer(buf) if k=='sc20' else g.run_buffer(buf,k)
   times[k].append((time.perf_counter()-t)/loops);answers[k]=v
 # Exact passed-only verification, independent Python implementation, after timed execution.
 passed={i for v in answers.values() for i,x in enumerate(v) if x in (1,2)};t=time.perf_counter();check={i:is_prime_bounded(ns[i]) for i in passed};val=time.perf_counter()-t
 rows={k:{'seconds':S.median(times[k]),'runs':times[k],'passes':v.count(1)+v.count(2),'exact':v.count(1),'false_positive':sum(not check[i] for i,x in enumerate(v) if x in (1,2)),'false_negative':sum(y and x not in (1,2) for x,y in zip(v,labels)),'status_diff_sc20':sum(x!=y for x,y in zip(v,answers['sc20']))} for k,v in answers.items()}
 # Diagnostic replay outside timing: live switches, early-exclusion benefit.
 b,p,t=g.probe(buf);eligible=[i for i,x in enumerate(b) if x!=255];extra=[i for i in eligible if gcd(ns[i],1517*2021*190747)==1]
 def blocks(ids):
  count=0;switched=0
  for i in range(0,len(ids),256):
   group=ids[i:i+256];s=group[:32]
   if len(s)==32 and sum(p[j] for j in s)>=28 and sum(p[j] and t[j] for j in s)<=8:count+=1;switched+=max(0,len(group)-32)
  return {'eligible':len(ids),'switched_blocks':count,'trace_first_inputs':switched}
 out['results'][name]={'count':len(ns),'known_primes':sum(labels),'sha256_native_u64':hashlib.sha256(buf.tobytes()).hexdigest(),'validation_seconds':val,'independently_checked_passes':len(passed),'live':blocks(eligible),'extra_live':blocks(extra),'extra_rejections':len(eligible)-len(extra),'profiles':rows};save();print(name,len(ns),sum(labels),[(k,round(v['seconds']*1000,3),v['false_positive'],v['false_negative']) for k,v in rows.items()],blocks(extra),flush=True)
run('fresh_random_u64',[r.getrandbits(64) for _ in range(1000000)])
run('fresh_odd_u64',[r.getrandbits(64)|1 for _ in range(1000000)])
old=json.loads((D/'cycle-19/final_benchmark.json').read_text());old18=json.loads((D/'cycle-18/benchmark.json').read_text())
for name in ('mixed_64bit','adversarial','fresh_carmichael'):
 rows=old['results'][name].get('inputs') or old18['results'][name]['inputs'];rows=[x for x in rows if 0<=int(x['n'])<2**64];run(name,[int(x['n']) for x in rows],[x['prime'] for x in rows])
 if name=='fresh_carmichael':
  # Mixed sequence with a hard block and easy block; no label supplied to policy.
  ns=[r.getrandbits(64)|1 for _ in range(10000)]+[int(x['n']) for x in rows]+[r.getrandbits(64)|1 for _ in range(10000)];run('changing_workload',ns)
for cls in (Micro,Gati):
 times=[]
 for _ in range(7):
  t=time.perf_counter();z=cls();times.append(time.perf_counter()-t);z.close()
 out[cls.__name__+'_setup_seconds']=S.median(times)
out['extra_chart_bytes']=1517+2021+190747//8+1;save();g.close();m.close()
