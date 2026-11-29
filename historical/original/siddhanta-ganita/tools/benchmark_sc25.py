"""SC25 unified direct classification benchmark; native uint64, exact labels and passed-only validation outside timer."""
import json,random,time,statistics as S,hashlib,sys,platform
from pathlib import Path
from src.siddhanta_cakra.gati import Gati
from src.siddhanta_cakra.trikala import Trikala
from src.siddhanta_cakra.laya import Laya
from src.siddhanta_cakra.samanvaya import Samanvaya
from src.siddhanta_cakra.ekikrta import Ekikrta
from src.prime_classification import is_prime_bounded
D=Path(__file__).resolve().parents[1]/'shared/dossiers/siddhanta-cakra';dest=D/'cycle-25';r=random.Random(250071);g=Gati();z=Trikala();w=Laya();h=Samanvaya();f=Ekikrta();out={'seed':250071,'platform':platform.platform(),'python':sys.version,'results':{}}
def save():(dest/'benchmark.json').write_text(json.dumps(out,indent=2))
def run(name,ns,labels=None):
 buf=g.pack(ns);labels=bytes(x==1 for x in g.run_buffer(buf,'mr')) if labels is None else bytes(labels)
 modes=['sc22_conditional','sc23_both_extended','sc24_seven','sc24_prefix','separate','fused','split','fused_small','split_small','fused_prefix','fused_mont','fused_mont_prefix','all','split_live','fused_small_prefix','gmp','mr'];times={k:[] for k in modes};answers={};loops=max(1,min(20,30000//len(ns)))
 def call(k):
  if k in ('gmp','mr'):return g.run_buffer(buf,k)
  if k.startswith('sc22_'):return z.run_buffer(buf,{'sc22_conditional':'conditional_chain','sc22_live':'conditional_live','sc22_adaptive':'adaptive_chain'}[k])
  if k.startswith('sc23_'):return w.run_buffer(buf,k[5:])
  if k.startswith('sc24_'):return h.run_buffer(buf,k[5:])
  return f.run_buffer(buf,k)
 for turn in range(3):
  for k in (modes if turn%2==0 else modes[::-1]):
   t=time.perf_counter()
   for _ in range(loops):v=call(k)
   times[k].append((time.perf_counter()-t)/loops);answers[k]=v
 passed={i for v in answers.values() for i,x in enumerate(v) if x in (1,2)};t=time.perf_counter();check={i:is_prime_bounded(ns[i]) for i in passed};val=time.perf_counter()-t
 rows={k:{'seconds':S.median(times[k]),'runs':times[k],'passes':v.count(1)+v.count(2),'exact':v.count(1),'false_positive':sum(not check[i] for i,x in enumerate(v) if x in (1,2)),'false_negative':sum(y and x not in (1,2) for x,y in zip(v,labels)),'status_diff_sc22':sum(x!=y for x,y in zip(v,answers['sc22_conditional']))} for k,v in answers.items()}
 out['results'][name]={'count':len(ns),'known_primes':sum(labels),'sha256_native_u64':hashlib.sha256(buf.tobytes()).hexdigest(),'validation_seconds':val,'independently_checked_passes':len(passed),'profiles':rows}
 if len(ns)<50000:
  odd=[n for n in ns if n>=3 and n&1];pass # no extra diagnostic power calls
 save();print(name,len(ns),sum(labels),[(k,round(v['seconds']*1000,3),v['false_positive'],v['false_negative']) for k,v in rows.items()],flush=True)
ns=[r.getrandbits(64) for _ in range(1000000)];run('fresh_random_u64',ns)
prime=[n for n,x in zip(ns,g.run_buffer(g.pack(ns),'mr')) if x==1];run('prime_only',prime,[True]*len(prime))
run('fresh_odd_u64',[r.getrandbits(64)|1 for _ in range(1000000)])
old=json.loads((D/'cycle-19/final_benchmark.json').read_text());old18=json.loads((D/'cycle-18/benchmark.json').read_text())
for name in ('mixed_64bit','adversarial','fresh_carmichael'):
 rows=old['results'][name].get('inputs') or old18['results'][name]['inputs'];rows=[x for x in rows if 0<=int(x['n'])<2**64];run(name,[int(x['n']) for x in rows],[x['prime'] for x in rows])
 if name=='fresh_carmichael':run('changing_workload',[r.getrandbits(64)|1 for _ in range(10000)]+[int(x['n']) for x in rows]+[r.getrandbits(64)|1 for _ in range(10000)])
run('dense_small',list(range(2,1000002)))
g.close();z.close();w.close();h.close();f.close();save()
