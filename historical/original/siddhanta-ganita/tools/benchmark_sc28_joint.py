"""SC28: matched native buffers; passed-only independent checks outside timing."""
import json,random,time,statistics as S,hashlib,sys,platform
from pathlib import Path
from src.siddhanta_cakra.gati import Gati
from src.siddhanta_cakra.mula import Mula,MODES
from src.prime_classification import is_prime_bounded
D=Path(__file__).resolve().parents[1]/'shared/dossiers/siddhanta-cakra';dest=D/'cycle-28';r=random.Random(280071);g=Gati();f=Mula();out={'seed':280071,'platform':platform.platform(),'python':sys.version,'results':{}}
if "--resume" in sys.argv and (dest/"joint_benchmark.json").exists():out=json.loads((dest/"joint_benchmark.json").read_text())
def save():(dest/'joint_benchmark.json').write_text(json.dumps(out,indent=2))
def run(name,ns,labels=None):
 if name in out["results"]:return
 buf=g.pack(ns);labels=bytes(x==1 for x in g.run_buffer(buf,'mr')) if labels is None else bytes(labels)
 modes=['direct','order','joint','joint_order'];times={k:[] for k in modes};answers={};loops=max(1,min(20,30000//len(ns)))
 def call(k):return g.run_buffer(buf,k) if k in ('gmp','mr') else f.run_buffer(buf,k)
 for turn in range(5):
  for k in (modes if turn%2==0 else modes[::-1]):
   t=time.perf_counter()
   for _ in range(loops):v=call(k)
   times[k].append((time.perf_counter()-t)/loops);answers[k]=v
 passed={i for k,v in answers.items() if k in MODES for i,x in enumerate(v) if x in (1,2)};t=time.perf_counter();check={n:is_prime_bounded(n) for n in {ns[i] for i in passed}};val=time.perf_counter()-t
 rows={k:{'seconds':S.median(times[k]),'runs':times[k],'passes':v.count(1)+v.count(2),'exact':v.count(1),'false_positive':sum(not y and x in (1,2) for x,y in zip(v,labels)),'passed_only_failed_check':sum(not check[ns[i]] for i,x in enumerate(v) if x in (1,2)) if k in MODES else None,'false_negative':sum(y and x not in (1,2) for x,y in zip(v,labels)),'candidate_diff_direct':sum((x in (1,2))!=(y in (1,2)) for x,y in zip(v,answers['direct'])) if k in MODES else None,'false_positive_examples':[str(n) for n,x,y in zip(ns,v,labels) if not y and x in (1,2)][:12]} for k,v in answers.items()}
 out['results'][name]={'count':len(ns),'known_primes':sum(labels),'sha256_native_u64':hashlib.sha256(buf.tobytes()).hexdigest(),'validation_seconds':val,'independently_checked_pass_occurrences':len(passed),'distinct_passes_validated':len(check),'profiles':rows,'order_counts':f.run_buffer(buf,'order',True)[1]};save();print(name,len(ns),sum(labels),[(k,round(v['seconds']*1000,3),v['false_positive'],v['false_negative'],v['exact']) for k,v in rows.items()],out['results'][name]['order_counts'],flush=True)
ns=[r.getrandbits(64) for _ in range(1000000)];run('fresh_random_u64',ns)
run('fresh_odd_u64',[r.getrandbits(64)|1 for _ in range(1000000)])
run('prime_only',[x for x,z in zip(ns,g.run_buffer(g.pack(ns),'mr')) if z==1])
for sign in [-1,1]:
 ns=[(r.randrange(1,2**(64-k))|1)*2**k+sign for k in range(28,61) for _ in range(1000)]
 run('structured_minus' if sign<0 else 'structured_plus',[n for n in ns if n<2**64])
old=json.loads((D/'cycle-19/final_benchmark.json').read_text());old18=json.loads((D/'cycle-18/benchmark.json').read_text())
for name in ('mixed_64bit','adversarial','fresh_carmichael'):
 rows=old['results'][name].get('inputs') or old18['results'][name]['inputs'];rows=[x for x in rows if 0<=int(x['n'])<2**64];run(name,[int(x['n']) for x in rows],[x['prime'] for x in rows])
run("trace_only_counterexamples",[647*191861,1187*152993,1607*110813],[False]*3)
g.close();f.close();save()
