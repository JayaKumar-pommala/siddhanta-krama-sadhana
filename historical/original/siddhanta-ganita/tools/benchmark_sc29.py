"""Same native buffer; exact labels and passed-input verification outside timed queries."""
import json,random,time,statistics as S,hashlib,platform,sys
from pathlib import Path
from src.siddhanta_cakra.gati import Gati
from src.siddhanta_cakra.vyapaka import Vyapaka
from src.prime_classification import is_prime_bounded
D=Path(__file__).resolve().parents[1]/'shared/dossiers/siddhanta-cakra';dest=D/'cycle-29';r=random.Random(290071);g=Gati();f=Vyapaka();out={'seed':290071,'platform':platform.platform(),'python':sys.version,'results':{}}
def save():(dest/'benchmark.json').write_text(json.dumps(out,indent=2))
def run(name,ns,labels=None):
 buf=g.pack(ns);labels=bytes(x==1 for x in g.run_buffer(buf,'mr')) if labels is None else bytes(labels)
 modes=['baseline','smooth','post','shared','gmp','mr'];times={k:[] for k in modes};answers={};loops=max(1,min(20,30000//len(ns)))
 def call(k):return g.run_buffer(buf,k) if k in ('gmp','mr') else f.run_buffer(buf,k)
 for turn in range(5):
  for k in (modes if turn%2==0 else modes[::-1]):
   t=time.perf_counter()
   for _ in range(loops):v=call(k)
   times[k].append((time.perf_counter()-t)/loops);answers[k]=v
 passed={i for k in ('baseline','smooth','post','shared') for i,x in enumerate(answers[k]) if x in (1,2)};t=time.perf_counter();check={n:is_prime_bounded(n) for n in {ns[i] for i in passed}};val=time.perf_counter()-t
 rows={k:{'seconds':S.median(times[k]),'runs':times[k],'passes':v.count(1)+v.count(2),'exact':v.count(1),'false_positive':sum(not y and x in (1,2) for x,y in zip(v,labels)),'false_negative':sum(y and x not in (1,2) for x,y in zip(v,labels)),'passed_only_failed_check':sum(not check[ns[i]] for i,x in enumerate(v) if x in (1,2)) if k in ('baseline','smooth','post','shared') else None} for k,v in answers.items()}
 out['results'][name]={'count':len(ns),'known_primes':sum(labels),'sha256_native_u64':hashlib.sha256(buf.tobytes()).hexdigest(),'validation_seconds':val,'independently_checked_pass_occurrences':len(passed),'distinct_passes_validated':len(check),'profiles':rows,'smooth_counts':f.run_buffer(buf,'smooth',True)[1],'post_counts':f.run_buffer(buf,'post',True)[1],'shared_counts':f.run_buffer(buf,'shared',True)[1],'new_exact_examples':[str(n) for n,a,b in zip(ns,answers['baseline'],answers['smooth']) if a==2 and b==1][:12]};save();print(name,len(ns),sum(labels),[(k,round(v['seconds']*1000,3),v['false_positive'],v['false_negative'],v['exact']) for k,v in rows.items()],out['results'][name]['smooth_counts'],flush=True)
ns=[r.getrandbits(64) for _ in range(1000000)];run('fresh_random_u64',ns);run('fresh_odd_u64',[r.getrandbits(64)|1 for _ in range(1000000)]);run('prime_only',[x for x,z in zip(ns,g.run_buffer(g.pack(ns),'mr')) if z==1])
for sign in (-1,1):
 ns=[]
 for factor in (2**12*3**8,2**10*5**7,2**7*3**5*7**4,3**12*5**6,2**15*11**5,2**18*13**4):
  ns.extend(r.randrange(1,2**64//factor)*factor+sign for _ in range(5000))
 run('smooth_plus' if sign==1 else 'smooth_minus',ns)
ns=[]
for A,B in [(2**10*3**7,5**6*7**4),(2**9*5**7,3**8*7**4),(2**7*7**6,3**8*5**5),(2**10*11**5,3**7*13**4)]:
 m=A*B;first=1+A*((-2*pow(A,-1,B))%B);ns.extend(first+m*r.randrange(1,(2**64-first)//m) for _ in range(5000))
run('joint_crt_structured',ns)
old=json.loads((D/'cycle-19/final_benchmark.json').read_text());old18=json.loads((D/'cycle-18/benchmark.json').read_text())
for name in ('mixed_64bit','adversarial','fresh_carmichael'):
 rows=old['results'][name].get('inputs') or old18['results'][name]['inputs'];rows=[x for x in rows if 0<=int(x['n'])<2**64];run(name,[int(x['n']) for x in rows],[x['prime'] for x in rows])
run('trace_counterexamples',[647*191861,1187*152993,1607*110813],[False]*3)
g.close();f.close();save()
