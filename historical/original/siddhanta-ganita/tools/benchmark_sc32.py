"""Same native buffer, matched prefilter; labels before timing, SC-passed check after."""
import json,random,time,statistics as S,hashlib,platform,sys
from pathlib import Path
from src.siddhanta_cakra.purna import Purna
from src.siddhanta_cakra.gati import Gati
from src.siddhanta_cakra.samksepa import Samksepa
from src.prime_classification import is_prime_bounded
D=Path(__file__).resolve().parents[1]/'shared/dossiers/siddhanta-cakra';dest=D/'cycle-32';r=random.Random(320071);g=Gati();f=Purna();s=Samksepa();out={'seed':320071,'platform':platform.platform(),'python':sys.version,'gmp_version':f.lib.sc30_gmp_version().decode(),'results':{}}
def save():(dest/'benchmark.json').write_text(json.dumps(out,indent=2))
def run(name,ns,labels=None):
 buf=g.pack(ns);labels=bytes(x==1 for x in g.run_buffer(buf,'mr')) if labels is None else bytes(labels)
 modes=['sc27','sc31_remaining','pruned','radical','selective','gmp','mr','mr_matched_gmp'];times={k:[] for k in modes};answers={};loops=max(1,min(10,30000//len(ns)))
 def call(k):
  if k=='sc27':return s.run_buffer(buf,'direct')
  if k=='sc31_remaining':return f.run_buffer(buf,'remaining')
  if k in ('gmp','mr'):return g.run_buffer(buf,k)
  if k=='mr_matched_gmp':return f.reference(buf,k)
  return f.run_buffer(buf,k)
 for turn in range(5):
  for k in (modes if turn%2==0 else modes[::-1]):
   t=time.perf_counter()
   for _ in range(loops):v=call(k)
   times[k].append((time.perf_counter()-t)/loops);answers[k]=v
 sc=modes[:5];passed={i for k in sc for i,x in enumerate(answers[k]) if x in (1,2)};t=time.perf_counter();check={n:is_prime_bounded(n) for n in {ns[i] for i in passed}};val=time.perf_counter()-t
 rows={k:{'ms':S.median(times[k])*1000,'runs_seconds':times[k],'passes':v.count(1)+v.count(2),'exact':v.count(1),'false_positive':sum(not y and x in (1,2) for x,y in zip(v,labels)),'false_negative':sum(y and x not in (1,2) for x,y in zip(v,labels)),'passed_only_failed':sum(not check[ns[i]] for i,x in enumerate(v) if x in (1,2)) if k in sc else None,'lost_exact_vs_sc31':sum(a==1 and b!=1 for a,b in zip(answers['sc31_remaining'],v)) if k in sc else None} for k,v in answers.items()}
 out['results'][name]={'count':len(ns),'known_primes':sum(labels),'sha256_native_u64':hashlib.sha256(buf.tobytes()).hexdigest(),'validation_seconds':val,'passed_occurrences':len(passed),'distinct_passes':len(check),'profiles':rows,'counts':{k:f.run_buffer(buf,'remaining' if k=='sc31_remaining' else k,True)[1] for k in sc[1:]}};save();print(name,len(ns),sum(labels),[(k,round(v['ms'],3),v['exact'],v['false_positive'],v['false_negative'],v['lost_exact_vs_sc31']) for k,v in rows.items()],flush=True)
ns=[r.getrandbits(64) for _ in range(500000)];run('random',ns);run('odd',[r.getrandbits(64)|1 for _ in range(500000)]);run('prime_only',[n for n,z in zip(ns,g.run_buffer(g.pack(ns),'mr')) if z==1])
for sign in (-1,1):
 ns=[]
 for factor in (2**12*3**8,2**10*5**7,2**7*3**5*7**4,3**12*5**6,2**15*11**5,2**18*13**4):ns.extend(r.randrange(1,2**64//factor)*factor+sign for _ in range(5000))
 run('smooth_plus' if sign==1 else 'smooth_minus',ns)
for A,B in [(2**18,3**12),(3**12,2**18),(2**18,5**8),(2**18,7**7),(2**10*3**7,5**6*7**4),(2**9*5**7,3**8*7**4)]:
 M=A*B;first=1+A*((-2*pow(A,-1,B))%B);run(f'rhythm_{A}_{B}',[first+M*r.randrange(1,(2**64-first)//M) for _ in range(20000)])
old=json.loads((D/'cycle-19/final_benchmark.json').read_text());old18=json.loads((D/'cycle-18/benchmark.json').read_text())
for name in ('mixed_64bit','adversarial','fresh_carmichael'):
 rows=old['results'][name].get('inputs') or old18['results'][name]['inputs'];rows=[x for x in rows if 0<=int(x['n'])<2**64];run(name,[int(x['n']) for x in rows],[x['prime'] for x in rows])
run('trace_counterexamples',[647*191861,1187*152993,1607*110813],[0]*3)
run('dense_small',list(range(2,1000002)))
g.close();f.close();s.close()
